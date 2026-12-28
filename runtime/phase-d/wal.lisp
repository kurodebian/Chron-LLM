;;;; Chron-LLM Phase-D Commit Kernel: Write-Ahead Logging Engine
;;;; File: runtime/phase-d/wal.lisp

(defpackage :chron.kernel.wal
  (:use :cl)
  (:export :write-prepare-record
           :write-commit-record
           :write-abort-record
           :write-checkpoint-record
           :recover-from-wal
           :open-wal-file
           :close-wal-file
           :wal-recovery-error
           :wal-recovery-error-reason
           :wal-recovery-error-tx-id
           :*default-wal-path*))

(in-package :chron.kernel.wal)

;; ============================================================================
;; 1. 物理フォーマット定数定義
;; ============================================================================

(defconstant +wal-magic+ #x43485741 "Magic bytes: 'CHWA'")
(defconstant +wal-version+ #x0202  "Format Version 2.2 (2.1 は CRC32C ではなく XOR を格納していたため非互換)")

(defconstant +rec-prepare+           #x01)
(defconstant +rec-commit+            #x02)
(defconstant +rec-abort+             #x03)
(defconstant +rec-checkpoint+        #x04)
(defconstant +rec-recovery-complete+ #x05)

(defconstant +header-size+ 48 "厳密な48バイト整列ヘッダー長")

(defparameter *max-payload-bytes* 65536 "ペイロードの最大許容バイト数 (64KB)")
(defparameter *default-wal-path* "chron-kernel.wal" "デフォルトWALパス")

;; ============================================================================
;; 2. 低レベルエンコード / デコードヘルパー
;; ============================================================================

(declaim (inline write-u16-le write-u32-le write-u64-le read-u32-le read-u64-le))

(defun write-u16-le (buf offset val)
  (setf (aref buf offset)       (ldb (byte 8 0) val)
        (aref buf (+ offset 1)) (ldb (byte 8 8) val)))

(defun write-u32-le (buf offset val)
  (dotimes (i 4)
    (setf (aref buf (+ offset i)) (ldb (byte 8 (* i 8)) val))))

(defun write-u64-le (buf offset val)
  (dotimes (i 8)
    (setf (aref buf (+ offset i)) (ldb (byte 8 (* i 8)) val))))

(defun read-u16-le (buf offset)
  (logior (aref buf offset)
          (ash (aref buf (+ offset 1)) 8)))

(defun read-u32-le (buf offset)
  (logior (aref buf offset)
          (ash (aref buf (+ offset 1)) 8)
          (ash (aref buf (+ offset 2)) 16)
          (ash (aref buf (+ offset 3)) 24)))

(defun read-u64-le (buf offset)
  (let ((val 0))
    (dotimes (i 8 val)
      (setf val (logior val (ash (aref buf (+ offset i)) (* i 8)))))))

(defparameter *crc32c-table*
  (let ((table (make-array 256 :element-type '(unsigned-byte 32))))
    (dotimes (n 256 table)
      (let ((c n))
        (dotimes (k 8)
          (setf c (if (logbitp 0 c) (logxor #x82F63B78 (ash c -1)) (ash c -1))))
        (setf (aref table n) c))))
  "CRC32C (Castagnoli) の反転多項式テーブル")

(defun compute-crc32c (vector len)
  "指定長までのバイト列から CRC32C チェックサムを計算"
  (let ((crc #xFFFFFFFF))
    (dotimes (i len (logxor crc #xFFFFFFFF))
      (setf crc (logxor (aref *crc32c-table* (logand #xFF (logxor crc (aref vector i))))
                        (ash crc -8))))))

(define-condition wal-recovery-error (error)
  ((reason :initarg :reason :reader wal-recovery-error-reason)
   (tx-id :initarg :tx-id :initform nil :reader wal-recovery-error-tx-id))
  (:documentation "確定済み履歴を安全に復元できない。原因は reason で区別する。")
  (:report (lambda (c stream)
             (format stream "WAL recovery stopped: ~A (tx ~A)"
                     (wal-recovery-error-reason c) (wal-recovery-error-tx-id c)))))

;; ============================================================================
;; 3. パッキング & POSIX アペンド
;; ============================================================================

(defun pack-record (&key type tx-id tentative-clock target-hash-128 payload-bytes)
  "48バイト固定ヘッダー + 可変長ペイロード + CRC32C + 8B境界パディングを生成"
  (let* ((payload-len (length payload-bytes))
         (hash-high (ldb (byte 64 64) target-hash-128))
         (hash-low  (ldb (byte 64 0)  target-hash-128))
         (raw-len (+ +header-size+ payload-len 4))
         (padding (mod (- 8 (mod raw-len 8)) 8))
         (total-len (+ raw-len padding))
         (buf (make-array total-len :element-type '(unsigned-byte 8) :initial-element 0)))

    ;; --- Header (48 Bytes) ---
    (write-u32-le buf 0  +wal-magic+)
    (write-u16-le buf 4  +wal-version+)
    (setf (aref buf 6)   type)
    (setf (aref buf 7)   0)               ; Flags
    (write-u64-le buf 8  tx-id)           ; TxID (8B Boundary)
    (write-u64-le buf 16 tentative-clock) ; Clock (8B Boundary)
    (write-u64-le buf 24 hash-high)       ; Target Hash High (8B Boundary)
    (write-u64-le buf 32 hash-low)        ; Target Hash Low (8B Boundary)
    (write-u32-le buf 40 payload-len)     ; Payload Len
    (write-u32-le buf 44 0)               ; Reserved

    ;; --- Payload (Offset 48〜) ---
    (when (> payload-len 0)
      (replace buf payload-bytes :start1 +header-size+))

    ;; --- CRC32C (Offset 48 + Payload-Len) ---
    (let* ((crc-offset (+ +header-size+ payload-len))
           (crc-val (compute-crc32c buf crc-offset)))
      (write-u32-le buf crc-offset crc-val))

    buf))

(defun append-and-sync (fd record-bytes)
  "POSIX 低レベル write と fdatasync によるアトミック追記"
  (handler-case
      (let ((written (sb-sys:with-pinned-objects (record-bytes)
                       (sb-posix:write fd (sb-sys:vector-sap record-bytes) (length record-bytes)))))
        (if (= written (length record-bytes))
            (progn
              (sb-posix:fdatasync fd)
              (values t :success))
            (values nil :partial-write)))
    (sb-posix:syscall-error (e)
      (values nil e))))

;; ============================================================================
;; 4. API (書き込み・オープン・クローズ)
;; ============================================================================

(defun open-wal-file (filepath)
  "追記専用モードで WAL ファイルを開く (O_CREAT | O_WRONLY | O_APPEND)"
  (sb-posix:open filepath 
                 (logior sb-posix:o-creat sb-posix:o-wronly sb-posix:o-append)
                 (logior sb-posix:s-irusr sb-posix:s-iwusr sb-posix:s-irgrp)))

(defun close-wal-file (fd)
  (sb-posix:close fd))

(defun payload-to-string (sexp)
  "呼び出し側の *package* や印字設定に依存しない表現を返す"
  (with-standard-io-syntax
    (let ((*print-readably* nil))
      (prin1-to-string sexp))))

(defun write-prepare-record (fd tx-id tentative-clock target-hash sexp-payload)
  (let* ((text (payload-to-string sexp-payload))
         (utf8-bytes (sb-ext:string-to-octets text :external-format :utf-8)))
    (cond
      ((> (length utf8-bytes) *max-payload-bytes*)
       (values nil :payload-too-large))
      ;; 復旧時に読み戻せない内容は、書き込む前に拒否する
      ((multiple-value-bind (sexp ok) (safe-read-sexp-from-utf8 utf8-bytes)
         (not (and ok (string= text (payload-to-string sexp)))))
       (values nil :unreadable-payload))
      (t
        (let ((rec (pack-record :type +rec-prepare+
                                :tx-id tx-id
                                :tentative-clock tentative-clock
                                :target-hash-128 target-hash
                                :payload-bytes utf8-bytes)))
          (append-and-sync fd rec))))))

(defun write-commit-record (fd tx-id tentative-clock)
  (let ((rec (pack-record :type +rec-commit+
                          :tx-id tx-id
                          :tentative-clock tentative-clock
                          :target-hash-128 0
                          :payload-bytes #())))
    (append-and-sync fd rec)))

(defun write-abort-record (fd tx-id)
  (let ((rec (pack-record :type +rec-abort+
                          :tx-id tx-id
                          :tentative-clock 0
                          :target-hash-128 0
                          :payload-bytes #())))
    (append-and-sync fd rec)))

;; ============================================================================
;; 5. スキャン & リカバリ (Fail-Stop Scan & Safe Reader)
;; ============================================================================

(defstruct wal-scan-result
  (tx-table     (make-hash-table) :type hash-table)
  (tx-payloads  (make-hash-table) :type hash-table)
  (tx-octets    (make-hash-table) :type hash-table) ; 同一 tx-id の内容照合用
  (commit-order '()               :type list) ; COMMIT レコードの出現順の tx-id
  (max-tx-id    0                 :type integer)
  (valid-offset 0                 :type integer))

(defun safe-read-sexp-from-utf8 (octets)
  "*read-eval* を nil に束縛して読む。第2値は読み取りに成功したかどうか。"
  (handler-case
      (with-standard-io-syntax
        (let ((*read-eval* nil))
          (values (read-from-string (sb-ext:octets-to-string octets :external-format :utf-8)) t)))
    (error () (values nil nil))))

(defun valid-record-at-p (buf start)
  "BUF の START から、検証を通る完全なレコードが始まるか"
  (let ((avail (- (length buf) start)))
    (and (>= avail (+ +header-size+ 4))
         (= (read-u32-le buf start) +wal-magic+)
         (= (read-u16-le buf (+ start 4)) +wal-version+)
         (let* ((payload-len (read-u32-le buf (+ start 40)))
                (crc-offset (+ +header-size+ payload-len)))
           (and (<= payload-len *max-payload-bytes*)
                (>= avail (+ crc-offset 4))
                (= (read-u32-le buf (+ start crc-offset))
                   (compute-crc32c (subseq buf start (+ start crc-offset)) crc-offset)))))))

(defun check-no-record-after (filepath valid-offset)
  "書きかけの末尾なら後ろに正常なレコードはない。あれば途中の破損なので停止する。
部分書き込み後の追記では 8 バイト境界もずれるため、全位置を調べる。"
  (when (probe-file filepath)
    (with-open-file (s filepath :element-type '(unsigned-byte 8))
      (let ((buf (make-array (- (file-length s) valid-offset) :element-type '(unsigned-byte 8))))
        (file-position s valid-offset)
        (read-sequence buf s)
        (when (loop for i from 1 below (length buf) thereis (valid-record-at-p buf i))
          (error 'wal-recovery-error :reason :mid-log-corruption))))))

(defun check-transition (result tx-id type octets)
  "同じ tx-id に、異なる内容や、解決後の矛盾するレコードがあれば停止する"
  (let ((state (gethash tx-id (wal-scan-result-tx-table result)))
        (known (gethash tx-id (wal-scan-result-tx-octets result))))
    (when (and (= type +rec-prepare+) known (not (equalp known octets)))
      (error 'wal-recovery-error :reason :txid-payload-conflict :tx-id tx-id))
    (when (or (and (= type +rec-prepare+) (member state '(:committed :aborted)))
              (and (= type +rec-commit+) (eq state :aborted))
              (and (= type +rec-abort+) (eq state :committed)))
      (error 'wal-recovery-error :reason :conflicting-resolution :tx-id tx-id))))

(defun scan-wal-file (filepath)
  (let ((result (make-wal-scan-result)))
    (when (probe-file filepath)
      (with-open-file (stream filepath :element-type '(unsigned-byte 8) :direction :input)
        (let ((file-len (file-length stream))
              (offset 0))
          (loop while (< offset file-len) do
            (let ((header-buf (make-array +header-size+ :element-type '(unsigned-byte 8))))
              ;; 1. ヘッダーサイズ判定
              (when (< (- file-len offset) +header-size+) (return))
              (read-sequence header-buf stream)

              ;; 2. Magic & Version Match
              (unless (= (read-u32-le header-buf 0) +wal-magic+) (return))
              ;; 別の版は破損ではない。退避・切り詰めの対象にせず停止する。
              (unless (= (read-u16-le header-buf 4) +wal-version+)
                (error 'wal-recovery-error :reason :unsupported-version))

              (let* ((type (aref header-buf 6))
                     (tx-id (read-u64-le header-buf 8))
                     (clock (read-u64-le header-buf 16))
                     (payload-len (read-u32-le header-buf 40)))

                ;; 3. ペイロード長判定
                (when (> payload-len *max-payload-bytes*) (return))
                (let* ((raw-rec-len (+ +header-size+ payload-len 4))
                       (padding (mod (- 8 (mod raw-rec-len 8)) 8))
                       (total-rec-len (+ raw-rec-len padding))
                       (full-rec-buf (make-array (+ +header-size+ payload-len) :element-type '(unsigned-byte 8)))
                       (crc-buf (make-array 4 :element-type '(unsigned-byte 8))))

                  (when (< (- file-len offset) total-rec-len) (return))

                  ;; ヘッダーコピーおよびデータ読み込み
                  (replace full-rec-buf header-buf)
                  (read-sequence full-rec-buf stream :start +header-size+ :end (+ +header-size+ payload-len))
                  (read-sequence crc-buf stream)

                  ;; 4. CRC32C 検証
                  (let ((computed-crc (compute-crc32c full-rec-buf (+ +header-size+ payload-len)))
                        (stored-crc (read-u32-le crc-buf 0)))
                    (unless (= computed-crc stored-crc)
                      (return))) ; 不一致時は Fail-Stop

                  ;; アライメントのパディングスキップ
                  (file-position stream (+ offset total-rec-len))

                  ;; 有効レコードの処理
                  (setf (wal-scan-result-max-tx-id result)
                        (max (wal-scan-result-max-tx-id result) tx-id))

                  (check-transition result tx-id type (subseq full-rec-buf +header-size+))
                  (ecase type
                    (#.+rec-prepare+
                     (setf (gethash tx-id (wal-scan-result-tx-octets result))
                           (subseq full-rec-buf +header-size+))
                     (setf (gethash tx-id (wal-scan-result-tx-table result)) :prepared)
                     (let ((payload-octets (subseq full-rec-buf +header-size+ (+ +header-size+ payload-len))))
                       (multiple-value-bind (sexp ok) (safe-read-sexp-from-utf8 payload-octets)
                         (when ok
                           (setf (gethash tx-id (wal-scan-result-tx-payloads result)) sexp)))))
                    (#.+rec-commit+
                     (unless (eq (gethash tx-id (wal-scan-result-tx-table result)) :committed)
                       (push tx-id (wal-scan-result-commit-order result)))
                     (setf (gethash tx-id (wal-scan-result-tx-table result)) :committed))
                    (#.+rec-abort+
                     (setf (gethash tx-id (wal-scan-result-tx-table result)) :aborted))
                    (#.+rec-checkpoint+ nil)
                    (#.+rec-recovery-complete+ nil))

                  (setf offset (+ offset total-rec-len))
                  (setf (wal-scan-result-valid-offset result) offset))))))))
    (setf (wal-scan-result-commit-order result)
          (nreverse (wal-scan-result-commit-order result)))
    result))

(defun recover-from-wal (filepath canonical-apply-fn)
  "起動時フック: クラッシュ後リカバリ (Quarantine Tail & 3-Way Recovery)

  批准済み規範 ADR-001/ADR-002 (RATIFIED_HUMAN 2026-11-11):
  - PREPARED は recovery 開始時に ABORT へ確定しない。IN_DOUBT として保全
    (isolated: canonical・replay set に出さない)。明示的な解決フレーム
    (COMMITTED / ABORTED) が到着するまで解決しない — CON-INV-07。
  - 部分末尾レコードは truncate しない。末尾は quarantine 退避ファイルへ
    保全し、WAL 本体のみ有効末尾へ正規化する (ADR-002: truncate には明示的に
    採択された storage 規範 + 記録済み evidence が必要)。"
  (let* ((scan-res (scan-wal-file filepath))
         (valid-off (wal-scan-result-valid-offset scan-res))
         (payloads (wal-scan-result-tx-payloads scan-res))
         (quarantine-path (format nil "~A.quarantine" filepath))
         (tail-octets nil))

    ;; 0. 確定済みの内容をすべて適用できることを、WAL に触れる前に確かめる
    (dolist (tx-id (wal-scan-result-commit-order scan-res))
      (unless (nth-value 1 (gethash tx-id payloads))
        (error 'wal-recovery-error :reason :missing-committed-payload :tx-id tx-id)))

    (check-no-record-after filepath valid-off)

    ;; 1. 部分末尾の Quarantine 退避 (退避であって切り捨てではない)
    (when (probe-file filepath)
      (let ((total (with-open-file (s filepath
                                    :element-type '(unsigned-byte 8)
                                    :direction :input)
                     (file-length s))))
        (when (> total valid-off)
          (setf tail-octets
                (with-open-file (s filepath
                                  :element-type '(unsigned-byte 8)
                                  :direction :input)
                  (file-position s valid-off)
                  (let ((buf (make-array (- total valid-off)
                                         :element-type '(unsigned-byte 8))))
                    (read-sequence buf s)
                    buf)))
          ;; 退避: 部分末尾 bytes を quarantine ファイルへ追記 + fdatasync
          ;; (ADR-003: 完全レコードの fdatasync が local linearization point。
          ;; 末尾退避は完全レコードではないため local scope の保全のみ)。
          (let ((qfd (sb-posix:open quarantine-path
                                   (logior sb-posix:o-creat
                                           sb-posix:o-wronly
                                           sb-posix:o-append)
                                   (logior sb-posix:s-irusr
                                           sb-posix:s-iwusr))))
            (unwind-protect
                ;; 退避が完全に終わるまで、WAL 本体は切り詰めない
                (unless (append-and-sync qfd tail-octets)
                  (error 'wal-recovery-error :reason :quarantine-failed))
              (sb-posix:close qfd)))
          ;; WAL 本体を有効末尾へ正規化 (bytes は quarantine に退避済み)。
          (sb-posix:truncate filepath valid-off))))

    ;; 2. 追記用 FD の取得
    (let ((fd (open-wal-file filepath)))
      (unwind-protect
           (progn
             ;; 3. ROLLFORWARD: COMMIT レコードの順に State Machine へ適用する。
             ;; :prepared は IN_DOUBT として保全する (ADR-001/002): ABORT を書かない・
             ;; 適用しない・解決しない。:aborted も適用しない。
             (when canonical-apply-fn
               (dolist (tx-id (wal-scan-result-commit-order scan-res))
                 (funcall canonical-apply-fn (gethash tx-id payloads))))

             ;; 4. Recovery Complete 発行
             (let ((rec (pack-record :type +rec-recovery-complete+
                                     :tx-id 0
                                     :tentative-clock 0
                                     :target-hash-128 0
                                     :payload-bytes #())))
               (unless (append-and-sync fd rec)
                 (error 'wal-recovery-error :reason :recovery-complete-write-failed))))
        (close-wal-file fd)))

    ;; 返り値: next-tx-id, valid-offset, 退避バイト数, quarantine パス
    (values (1+ (wal-scan-result-max-tx-id scan-res)) valid-off
            (if tail-octets (length tail-octets) 0) quarantine-path)))