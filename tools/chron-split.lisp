;;;; chron-split: 文書をバイト単位で無改変のまま小分けする
;;;; 使い方: sbcl --script chron-split.lisp 出力先(未作成) 入力ファイル...

(defparameter *max-bytes* 2000)

(defun read-lines (path)
  "改行を含んだまま行に分ける。latin-1 なので 1文字=1バイト。"
  (with-open-file (in path :external-format :latin-1)
    (let ((lines '()) (buf (make-string-output-stream)))
      (loop for c = (read-char in nil)
            while c
            do (when (char= c (code-char 0))
                 (error "~a: バイナリか UTF-16 のため扱えません" path))
               (write-char c buf)
               (when (char= c #\Newline)
                 (push (get-output-stream-string buf) lines)))
      (let ((rest (get-output-stream-string buf)))
        (when (plusp (length rest)) (push rest lines)))
      (coerce (nreverse lines) 'vector))))

(defun trim (s) (string-trim '(#\Space #\Tab #\Return #\Newline) s))
(defun blank-p (s) (string= (trim s) ""))

(defun utf8-as-latin-1 (s)
  "latin-1 の出力に UTF-8 のまま書けるように変換する"
  (map 'string #'code-char (sb-ext:string-to-octets s :external-format :utf-8)))

(defun strip-bom (line)
  "判定用に先頭の UTF-8 BOM を外す(出力する内容は変えない)"
  (let ((bom (map 'string #'code-char '(#xEF #xBB #xBF))))
    (if (and (>= (length line) 3) (string= bom line :end2 3))
        (subseq line 3)
        line)))

(defun file-format (path)
  (let ((e (string-downcase (or (pathname-type path) ""))))
    (cond ((member e '("md" "markdown") :test #'string=) :markdown)
          ((member e '("lisp" "lsp" "cl" "asd" "sexp" "scm" "el") :test #'string=) :sexp)
          ((string= e "json") :json)
          ((member e '("txt" "") :test #'string=) :text)
          (t :code))))

(defun fence (line)
  "``` や ~~~ の行なら (文字 個数 後続) を返す"
  (let* ((s (trim line))
         (c (and (plusp (length s)) (char s 0))))
    (when (member c '(#\` #\~))
      (let ((n (or (position c s :test-not #'char=) (length s))))
        (when (>= n 3) (list c n (trim (subseq s n))))))))

(defun heading-level (line)
  "見出し行なら階層(1-6)、違えば nil"
  (let* ((s (string-left-trim " " line))
         (n (or (position #\# s :test-not #'char=) (length s))))
    (and (<= 1 n 6) (< n (length s)) (member (char s n) '(#\Space #\Tab)) n)))

(defun scan-depth (line state fmt)
  "state = (括弧の深さ 文字列内か ブロックコメント深さ)"
  (destructuring-bind (depth str com) state
    (let ((i 0) (n (length line)) (lisp (eq fmt :sexp)))
      (loop while (< i n) do
        (let ((c (char line i))
              (d (if (< (1+ i) n) (char line (1+ i)) #\Space)))
          (cond ((plusp com)
                 (cond ((and (char= c #\|) (char= d #\#)) (decf com) (incf i))
                       ((and (char= c #\#) (char= d #\|)) (incf com) (incf i))))
                (str (cond ((char= c #\\) (incf i))
                           ((char= c #\") (setf str nil))))
                ((char= c #\") (setf str t))
                ((and lisp (char= c #\;)) (return))
                ((and lisp (char= c #\#) (char= d #\|)) (incf com) (incf i))
                ((and lisp (char= c #\#) (char= d #\\)) (incf i 2))
                ((member c (if lisp '(#\() '(#\{ #\[))) (incf depth))
                ((member c (if lisp '(#\)) '(#\} #\]))) (decf depth))))
        (incf i)))
    (list depth str com)))

(defstruct chunk kind heading path start end)

(defun split-lines (lines fmt)
  (let ((chunks '()) (start 0) (kind :text) (heading "") (stack '())
        (open nil) (state (list 0 nil 0)) (n (length lines)))
    (labels ((cut (end)
               (when (> end start)
                 (push (make-chunk :kind kind :heading heading
                                   :path (reverse (mapcar #'cdr stack))
                                   :start start :end end)
                       chunks)
                 (setf start end))
               (setf kind (case fmt (:sexp :sexp) (:json :json) (:code :code) (t :text)))))
      (cut 0)
      (dotimes (i n)
        (let* ((line (if (zerop i) (strip-bom (aref lines i)) (aref lines i)))
               (next (and (< (1+ i) n) (aref lines (1+ i))))
               (para-end (and (blank-p line) next (not (blank-p next)))))
          (case fmt
            (:markdown
             (let ((f (fence line))
                   (level (heading-level line)))
               (cond (open
                      (when (and f (char= (first f) (first open))
                                 (>= (second f) (second open)) (string= (third f) ""))
                        (setf open nil)
                        (cut (1+ i))))
                     (f (cut i) (setf open f kind :code))
                     (level
                      (cut i)
                      (setf heading (trim line) kind :heading)
                      ;; 同じ階層以下の見出しを捨てて積み直す
                      (loop while (and stack (>= (car (first stack)) level))
                            do (pop stack))
                      (push (cons level heading) stack)
                      (cut (1+ i)))
                     (para-end (cut (1+ i))))))
            ((:sexp :json)
             (setf state (scan-depth line state fmt))
             (destructuring-bind (depth str com) state
               (when (and (not str) (zerop com)
                          (if (eq fmt :sexp)
                              (and (<= depth 0) para-end)
                              (and (<= depth 1)
                                   (let ((s (trim line)))
                                     (and (plusp (length s))
                                          (char= (char s (1- (length s))) #\,))))))
                 (cut (1+ i)))))
            (:code
             (when (and para-end (not (member (char next 0) '(#\Space #\Tab))))
               (cut (1+ i))))
            (t (when para-end (cut (1+ i)))))))
      (cut n))
    (nreverse chunks)))

(defun resize (c lines)
  "長い地の文だけを行の境目で分ける。コード類は分けない。"
  (if (not (eq (chunk-kind c) :text))
      (list c)
      (let ((out '()) (s (chunk-start c)) (size 0))
        (loop for i from (chunk-start c) below (chunk-end c)
              for len = (length (aref lines i))
              do (when (and (> (+ size len) *max-bytes*) (> i s))
                   (let ((p (copy-chunk c)))
                     (setf (chunk-start p) s (chunk-end p) i)
                     (push p out))
                   (setf s i size 0))
                 (incf size len))
        (let ((p (copy-chunk c)))
          (setf (chunk-start p) s)
          (push p out))
        (nreverse out))))

(defun process (input source outdir)
  (let* ((lines (read-lines input))
         (chunks (loop for c in (split-lines lines (file-format input))
                       append (resize c lines)))
         (files '()))
    (ensure-directories-exist outdir)
    (with-open-file (idx (merge-pathnames "index.sexp" outdir)
                         :direction :output :external-format :latin-1)
      (loop for c in chunks
            for k from 1
            for id = (format nil "C~4,'0d" k)
            for file = (merge-pathnames (format nil "~a.txt" id) outdir)
            for size = 0
            do (with-open-file (out file :direction :output :external-format :latin-1)
                 (loop for i from (chunk-start c) below (chunk-end c)
                       do (write-string (aref lines i) out)
                          (incf size (length (aref lines i)))))
               (push file files)
               (with-standard-io-syntax
                 (let ((*print-readably* nil))
                   (prin1 (list :id id :source (utf8-as-latin-1 source)
                                :kind (chunk-kind c) :heading (chunk-heading c)
                                :path (chunk-path c)
                                :lines (list (1+ (chunk-start c)) (chunk-end c))
                                :bytes size :oversize (> size *max-bytes*))
                          idx)
                   (terpri idx)))))
    ;; 断片を1行ずつ原本と照合する(全体を連結しないので長文でも落ちない)
    (let ((i 0) (n (length lines)))
      (dolist (f (reverse files))
        (loop for line across (read-lines f)
              do (unless (and (< i n) (string= line (aref lines i)))
                   (error "~a: 原本と一致しません" source))
                 (incf i)))
      (unless (= i n) (error "~a: 原本と一致しません" source))
      (format t "OK ~a: ~d 断片~%" source (length chunks)))))

(destructuring-bind (&optional out &rest inputs) (rest sb-ext:*posix-argv*)
  (unless (and out inputs)
    (format t "使い方: sbcl --script chron-split.lisp 出力先 入力ファイル...~%")
    (sb-ext:exit :code 1))
  (let ((root (sb-ext:parse-native-namestring out nil *default-pathname-defaults*
                                              :as-directory t)))
    (when (probe-file root)
      (format t "出力先がすでにあります: ~a~%" out)
      (sb-ext:exit :code 1))
    (loop for in in inputs
          for k from 1
          for path = (sb-ext:parse-native-namestring in)
          do (process path in (merge-pathnames
                               (format nil "~3,'0d-~a/" k (or (pathname-type path) "noext"))
                               root)))))