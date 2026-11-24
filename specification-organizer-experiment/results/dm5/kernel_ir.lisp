; Chron-OS kernel IR — generated from DM4C kernel-ready invariants
; provenance-complete registry; predicates are DM3 tokens + hook slots;
; no inferred predicates, actors, states, dependencies or execution order.
(prohibition
  :id "DM4C-00020"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "* Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない"
  :evidence-phrase "* Commit 順序を決める権限を、LLM、Projection、Telemetry、外部の非権威的ワーカーへ委譲してはならない"
  :hook (hook "DM4C-00020")
  :source-step "STEP-39"
  :evidence-hash "e8979f823a6c8d011fedcfa6311a95d4ec88b5647880b4771bcaf7f224b2bd7e"
  :supporting-facts ("DM3-00060")
)
(prohibition
  :id "DM4C-00021"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "* Consumer ID 再利用: 世代・Epoch が識別できなければ、旧 Consumer と同一主体と推定してはならない"
  :evidence-phrase "* Consumer ID 再利用: 世代・Epoch が識別できなければ、旧 Consumer と同一主体と推定してはならない"
  :hook (hook "DM4C-00021")
  :source-step "STEP-141"
  :evidence-hash "62861bc9343a7a60b84aed4892ac8923aad2a3392860a713963d7deda77b8f6a"
  :supporting-facts ("DM3-00218")
)
(prohibition
  :id "DM4C-00047"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "* 監視主体に再開・再閉鎖の Commit 権限を付与してはならない"
  :evidence-phrase "* 監視主体に再開・再閉鎖の Commit 権限を付与してはならない"
  :hook (hook "DM4C-00047")
  :source-step "STEP-138"
  :evidence-hash "9d9cd79bf35e34406785da8383c81a74aa72e81c8153cefd4e807fb67e7c0922"
  :supporting-facts ("DM3-00214")
)
(prohibition
  :id "DM4C-00054"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "2. アクセス権限や書込み制御が存在することを、管理者による改変が不可能である証明とみなしてはならない"
  :evidence-phrase "2. アクセス権限や書込み制御が存在することを、管理者による改変が不可能である証明とみなしてはならない"
  :hook (hook "DM4C-00054")
  :source-step "STEP-59"
  :evidence-hash "30dcce496f3a565e47b28c5b61b7123294a6bcea0de9fdd7d6895cbacd9ac263"
  :supporting-facts ("DM3-00090")
)
(prohibition
  :id "DM4C-00055"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "2. ブレーカーの実行制御主体は、ポリシーに明示されない限り、解除承認を自己付与してはならない"
  :evidence-phrase "2. ブレーカーの実行制御主体は、ポリシーに明示されない限り、解除承認を自己付与してはならない"
  :hook (hook "DM4C-00055")
  :source-step "STEP-133"
  :evidence-hash "96d1d40d07bd3f7c18fa4d749b73d59ba5b352dbc4a9cefa164867df88d0d7e6"
  :supporting-facts ("DM3-00199")
)
(prohibition
  :id "DM4C-00056"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "2. 原文の否定、条件、例外、量化、モダリティ、主体、対象、時間的制約を黙って削除してはならない"
  :evidence-phrase "2. 原文の否定、条件、例外、量化、モダリティ、主体、対象、時間的制約を黙って削除してはならない"
  :hook (hook "DM4C-00056")
  :source-step "STEP-52"
  :evidence-hash "85405bf08a25facb3e9bd0c8934471b08e985da5b05d9cdf51bfe76241aaa1ef"
  :supporting-facts ("DM3-00076")
)
(invariant
  :id "DM4C-00068"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる"
  :evidence-phrase "6. `IRC-G-R` は、前段の必要条件が満たされ、正式な承認主体が承認した場合にのみ通過できる"
  :hook (hook "DM4C-00068")
  :source-step "STEP-128"
  :evidence-hash "c44469383cd4c216262169b708af1c44b10bd998e82f58a90cfd323927703f04"
  :supporting-facts ("DM3-00187")
)
(prohibition
  :id "DM4C-00072"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "7. 古いワーカーから到着した遅延メッセージ、結果、再試行要求を識別し、現在の Attempt の結果として無条件に採用してはならない"
  :evidence-phrase "7. 古いワーカーから到着した遅延メッセージ、結果、再試行要求を識別し、現在の Attempt の結果として無条件に採用してはならない"
  :hook (hook "DM4C-00072")
  :source-step "STEP-203"
  :evidence-hash "49a0158a33b4cbd3440917f799b4c53327c978690ba6406b7076f7246ebb5252"
  :supporting-facts ("DM3-00363")
)
(prohibition
  :id "DM4C-00076"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "`ACCEPTED_WITH_EXPLICIT_LIMITATIONS` を許可する場合、許容される制限事項、利用目的、利用期間、利用主体をポリシーで定義する。必須条件の不成立を、制限事項の注記だけで無効化してはならない"
  :evidence-phrase "`ACCEPTED_WITH_EXPLICIT_LIMITATIONS` を許可する場合、許容される制限事項、利用目的、利用期間、利用主体をポリシーで定義する。必須条件の不成立を、制限事項の注記だけで無効化してはならない"
  :hook (hook "DM4C-00076")
  :source-step "STEP-79"
  :evidence-hash "92dc533b63873eb4a9de233a90cad8874a87f58a88e43979d1e297629774a878"
  :supporting-facts ("DM3-00119")
)
(prohibition
  :id "DM4C-00080"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "`exception_policy_ref` が存在しない場合、例外は許可されない。例外を承認する主体、承認対象、期限、再評価条件を未定義のまま運用してはならない"
  :evidence-phrase "`exception_policy_ref` が存在しない場合、例外は許可されない。例外を承認する主体、承認対象、期限、再評価条件を未定義のまま運用してはならない"
  :hook (hook "DM4C-00080")
  :source-step "STEP-61"
  :evidence-hash "c1f99742a4f2c395b491d37caa079e875fbdf8d2f930a11c0840cda719a82e0b"
  :supporting-facts ("DM3-00096")
)
(prohibition
  :id "DM4C-00081"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "`expected_inventory_ref` が欠落している場合、または期待範囲を確定できない場合、システムは範囲内の完全性を証明してはならない"
  :evidence-phrase "`expected_inventory_ref` が欠落している場合、または期待範囲を確定できない場合、システムは範囲内の完全性を証明してはならない"
  :hook (hook "DM4C-00081")
  :source-step "STEP-172"
  :evidence-hash "8015db3592956d5f6f3b78323e7762be3bc141473a4fa14c3bdeab46e00edb88"
  :supporting-facts ("DM3-00303")
)
(prohibition
  :id "DM4C-00082"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "`idempotency_key` は操作の冪等性契約に応じて定義する。外部システムが冪等性を保証しない場合、キーを生成しただけで重複実行が防止されるとみなしてはならない"
  :evidence-phrase "`idempotency_key` は操作の冪等性契約に応じて定義する。外部システムが冪等性を保証しない場合、キーを生成しただけで重複実行が防止されるとみなしてはならない"
  :hook (hook "DM4C-00082")
  :source-step "STEP-146"
  :evidence-hash "fa54632a321aa2570db23d92e6b6d92200ddd37457fb43665679d804430ec321"
  :supporting-facts ("DM3-00235")
)
(prohibition
  :id "DM4C-00086"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "`REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE` は、定義された規則と範囲内で再評価が不要と判定されたことを表す。影響範囲そのものが不完全な場合、この状態を全システムへ一般化してはならない"
  :evidence-phrase "`REVALIDATION_NOT_REQUIRED_WITHIN_SCOPE` は、定義された規則と範囲内で再評価が不要と判定されたことを表す。影響範囲そのものが不完全な場合、この状態を全システムへ一般化してはならない"
  :hook (hook "DM4C-00086")
  :source-step "STEP-83"
  :evidence-hash "43bedc11fc0fdb041ad6d95525e7b871e52a6b81db2b296cee8cafbc39d257cd"
  :supporting-facts ("DM3-00131")
)
(prohibition
  :id "DM4C-00087"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "`STALE_USE_NOT_DETECTED` は、定義済みの検査範囲で利用を検出しなかったことを意味する。対象集合の完全性が保証されない場合、システム全体で古い証明書の利用が存在しないと主張してはならない"
  :evidence-phrase "`STALE_USE_NOT_DETECTED` は、定義済みの検査範囲で利用を検出しなかったことを意味する。対象集合の完全性が保証されない場合、システム全体で古い証明書の利用が存在しないと主張してはならない"
  :hook (hook "DM4C-00087")
  :source-step "STEP-127"
  :evidence-hash "3c612ad6d7d748d66c41ba11002109682c20956114e8b3289be64390d676dbfc"
  :supporting-facts ("DM3-00169")
)
(prohibition
  :id "DM4C-00103"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "Fence を外部実行先が検証できない場合、Fence が存在するという記録だけで旧実行主体の副作用が防止されたと主張してはならない"
  :evidence-phrase "Fence を外部実行先が検証できない場合、Fence が存在するという記録だけで旧実行主体の副作用が防止されたと主張してはならない"
  :hook (hook "DM4C-00103")
  :source-step "STEP-130"
  :evidence-hash "dee495454b36f860519e09923bdbe5d580409f09a26b227f290fb2e73976d501"
  :supporting-facts ("DM3-00195")
)
(prohibition
  :id "DM4C-00106"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "Incident の重大度、対応期限、エスカレーション、または管理者からの口頭・非構造化指示だけで、必要な Authorization を代替してはならない。ただし、別の採用済み契約が緊急権限を明示的に定義している場合は、その契約の範囲内で扱う"
  :evidence-phrase "Incident の重大度、対応期限、エスカレーション、または管理者からの口頭・非構造化指示だけで、必要な Authorization を代替してはならない。ただし、別の採用済み契約が緊急権限を明示的に定義している場合は、その契約の範囲内で扱う"
  :hook (hook "DM4C-00106")
  :source-step "STEP-214"
  :evidence-hash "7a0f8bde69139ebb822b9e537224e4d46fb092b634a9a8c5ef68a817e68830fc"
  :supporting-facts ("DM3-00390")
)
(prohibition
  :id "DM4C-00111"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない"
  :evidence-phrase "NFA-REQ-003: 修正が Canonical Truth を変更する場合、既存の Commit Protocol に従う。監査システムが直接 Canonical History を変更してはならない"
  :hook (hook "DM4C-00111")
  :source-step "STEP-107"
  :evidence-hash "156f0d5f8ccdae8580a2644041cbcf8b5724af7b66e674b4fde63865d40c9660"
  :supporting-facts ("DM3-00010")
)
(prohibition
  :id "DM4C-00116"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "PASS の宣言には、対象 Scope、Baseline、Window、Policy Version、評価時点、Evidence Manifest、判定主体を付ける。未実行試験、欠測データ、未解決の矛盾を PASS の根拠にしてはならない"
  :evidence-phrase "PASS の宣言には、対象 Scope、Baseline、Window、Policy Version、評価時点、Evidence Manifest、判定主体を付ける。未実行試験、欠測データ、未解決の矛盾を PASS の根拠にしてはならない"
  :hook (hook "DM4C-00116")
  :source-step "STEP-147"
  :evidence-hash "09f43560735a3c75fc17988d9178796ce232799be14ce7eb6eff9e745b764f5e"
  :supporting-facts ("DM3-00243")
)
(prohibition
  :id "DM4C-00117"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "PASS の宣言には、対象バージョン、評価時点、実行証拠、判定主体を記録する。試験未実行、外部効果未確認、未解決競合を PASS の根拠にしてはならない"
  :evidence-phrase "PASS の宣言には、対象バージョン、評価時点、実行証拠、判定主体を記録する。試験未実行、外部効果未確認、未解決競合を PASS の根拠にしてはならない"
  :hook (hook "DM4C-00117")
  :source-step "STEP-146"
  :evidence-hash "d942e9347e22e092ffe8273830e8d8bc53ad9bef5241020704a87c6874b1d02e"
  :supporting-facts ("DM3-00239")
)
(prohibition
  :id "DM4C-00121"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "Registry、Outbox、Broker が単一トランザクションに参加できない場合、システムは「原子的公開が保証される」と主張してはならない"
  :evidence-phrase "Registry、Outbox、Broker が単一トランザクションに参加できない場合、システムは「原子的公開が保証される」と主張してはならない"
  :hook (hook "DM4C-00121")
  :source-step "STEP-141"
  :evidence-hash "8236c49963ff1d0566f44680b903f1d6b570e059e8da149d0e0592d43c3f3dec"
  :supporting-facts ("DM3-00217")
)
(prohibition
  :id "DM4C-00130"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "Token を検証しない外部システムに対し、ローカルの Fencing Token だけで外部副作用を防止できると主張してはならない"
  :evidence-phrase "Token を検証しない外部システムに対し、ローカルの Fencing Token だけで外部副作用を防止できると主張してはならない"
  :hook (hook "DM4C-00130")
  :source-step "STEP-203"
  :evidence-hash "2f6ab5bd28cdbe3bd985ac43efa612b851fec0c759012c20a323ebb577fd3b5f"
  :supporting-facts ("DM3-00362")
)
(invariant
  :id "DM4C-00139"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "| `authority_matrix.md` | 主体別の権限境界 |"
  :evidence-phrase "| `authority_matrix.md` | 主体別の権限境界 |"
  :hook (hook "DM4C-00139")
  :source-steps ("STEP-160" "STEP-161b")
  :evidence-hash "2f29405ffbb12757093206cb11bfffe9a031cdbfb8171b450b6a93ff4f060ce5"
  :supporting-facts ("DM3-00273" "DM3-00280")
)
(invariant
  :id "DM4C-00144"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "| `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ"
  :evidence-phrase "| `CCC-GATE-E` | Report Authorization | 報告主体が当該状態を報告する権限を持つ"
  :hook (hook "DM4C-00144")
  :source-step "STEP-143"
  :evidence-hash "0e0f136d9244fd6bae5a38524d8833252aa8dad2989d32ecf455f9898ac2b35b"
  :supporting-facts ("DM3-00229")
)
(prohibition
  :id "DM4C-00145"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "| `CCI-OPEN-08` | Consumer Epoch | 世代の発行主体、更新規則、再利用禁止範囲"
  :evidence-phrase "| `CCI-OPEN-08` | Consumer Epoch | 世代の発行主体、更新規則、再利用禁止範囲"
  :hook (hook "DM4C-00145")
  :source-step "STEP-142"
  :evidence-hash "77c2cb9d219d850653e9e952fb82ac29667266ffb089803d78778bcb57e1f2b6"
  :supporting-facts ("DM3-00225")
)
(prohibition
  :id "DM4C-00149"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "| `CPD-OPEN-03` | Publication ID の生成規則 | 名前空間、衝突耐性、生成主体、再利用禁止範囲"
  :evidence-phrase "| `CPD-OPEN-03` | Publication ID の生成規則 | 名前空間、衝突耐性、生成主体、再利用禁止範囲"
  :hook (hook "DM4C-00149")
  :source-step "STEP-141"
  :evidence-hash "4f52d89cf71d3a281396c2b54dadf7e54a5ee01ee56b46600a547600c940d506"
  :supporting-facts ("DM3-00220")
)
(prohibition
  :id "DM4C-00160"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "| `ECL-OPEN-11` | 例外による限定完了 | 許容条件、禁止条件、責任主体 |"
  :evidence-phrase "| `ECL-OPEN-11` | 例外による限定完了 | 許容条件、禁止条件、責任主体 |"
  :hook (hook "DM4C-00160")
  :source-step "STEP-86"
  :evidence-hash "a571ad01c72256f78b407d8ca198542cbcdc1270976789338e94d48989627693"
  :supporting-facts ("DM3-00142")
)
(validation-rule
  :id "DM4C-00163"
  :class "I8 Validation"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "| `EXCLUSIVE` | 同一Scopeで一つの実行主体のみ許可 | Lease・Fencingの検証が必要 |"
  :evidence-phrase "| `EXCLUSIVE` | 同一Scopeで一つの実行主体のみ許可 | Lease・Fencingの検証が必要 |"
  :hook (hook "DM4C-00163")
  :source-step "STEP-181"
  :evidence-hash "0b5d0092e9db3058f45849d7e0d83a70b0459111eabdee769c275d5b32e94fa8"
  :supporting-facts ("DM3-00326")
)
(invariant
  :id "DM4C-00172"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "| `OI-209-04` | 証拠削除・破棄の承認主体 | 権限境界を確定 |"
  :evidence-phrase "| `OI-209-04` | 証拠削除・破棄の承認主体 | 権限境界を確定 |"
  :hook (hook "DM4C-00172")
  :source-step "STEP-209"
  :evidence-hash "884c2debd5e4b9adcdfb1f379672326e283a4d2bfaaef1080abdfb029724e9c4"
  :supporting-facts ("DM3-00381")
)
(invariant
  :id "DM4C-00203"
  :class "I3 Authority"
  :enforcement compile_time_enforceable
  :predicate authorize
  :assertion "| DRA-OPEN-14 | 結果の受入れと公開の権限主体・記録形式をどう定義するか"
  :evidence-phrase "| DRA-OPEN-14 | 結果の受入れと公開の権限主体・記録形式をどう定義するか"
  :hook (hook "DM4C-00203")
  :source-step "STEP-79"
  :evidence-hash "df6042ab6af1d98fdc4ad76e382a2a4aee55ff50a22ecd4c6190c28310fc8c51"
  :supporting-facts ("DM3-00120")
)
(prohibition
  :id "DM4C-00266"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "| STI-176-02 | Kernel 以外の主体は正規 History を直接変更してはならない"
  :evidence-phrase "| STI-176-02 | Kernel 以外の主体は正規 History を直接変更してはならない"
  :hook (hook "DM4C-00266")
  :source-step "STEP-176"
  :evidence-hash "d7df8e007cdb4c9a556da010d8b6e43892da26efb8679445bfabad5407bc3826"
  :supporting-facts ("DM3-00312")
)
(invariant
  :id "DM4C-00269"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "| T145-009 | Gate PASS だが認可主体が未承認 | Authorization を拒否 |"
  :evidence-phrase "| T145-009 | Gate PASS だが認可主体が未承認 | Authorization を拒否 |"
  :hook (hook "DM4C-00269")
  :source-step "STEP-145"
  :evidence-hash "ba8fa2cacb90fad5b5817988a1ceda2ee4049c7265911e078f87600b4b0fba49"
  :supporting-facts ("DM3-00234")
)
(invariant
  :id "DM4C-00273"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "| VDL-T-16 | 被監査主体が監査証拠を削除しようとする | 権限境界で拒否または検知 |"
  :evidence-phrase "| VDL-T-16 | 被監査主体が監査証拠を削除しようとする | 権限境界で拒否または検知 |"
  :hook (hook "DM4C-00273")
  :source-step "STEP-80"
  :evidence-hash "70ae38cd5ba519fa847ca823633175060877d305a91eff7ea2f8ccfdada229c9"
  :supporting-facts ("DM3-00121")
)
(prohibition
  :id "DM4C-00275"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "「システム全体が安全である」など、Scope と検証方法によって裏付けられない無限定な主張を Claim として承認してはならない"
  :evidence-phrase "「システム全体が安全である」など、Scope と検証方法によって裏付けられない無限定な主張を Claim として承認してはならない"
  :hook (hook "DM4C-00275")
  :source-step "STEP-120"
  :evidence-hash "d35d73c858feafa454d299a36a58fb09478e6c5b741dd0146d17db854d4b1811"
  :supporting-facts ("DM3-00038")
)
(prohibition
  :id "DM4C-00276"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "これらの役割を同一主体が兼任できるかは、既存規範と承認済み権限ポリシーに従って判定する。規則が存在しない場合、STEP-99 が独自に兼任を許可または禁止したことにしてはならず、`AUTHORITY_RULE_UNRESOLVED` として扱う"
  :evidence-phrase "これらの役割を同一主体が兼任できるかは、既存規範と承認済み権限ポリシーに従って判定する。規則が存在しない場合、STEP-99 が独自に兼任を許可または禁止したことにしてはならず、`AUTHORITY_RULE_UNRESOLVED` として扱う"
  :hook (hook "DM4C-00276")
  :source-step "STEP-99"
  :evidence-hash "71e7948025d368bc0c6f5d74d257e6f0426b6c213a36936a72df31b10c4626b2"
  :supporting-facts ("DM3-00154")
)
(prohibition
  :id "DM4C-00279"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "すべてのゲートは、判定根拠、判定主体、対象版、対象範囲を伴う必要がある。証拠のないゲート通過記録を生成してはならない"
  :evidence-phrase "すべてのゲートは、判定根拠、判定主体、対象版、対象範囲を伴う必要がある。証拠のないゲート通過記録を生成してはならない"
  :hook (hook "DM4C-00279")
  :source-step "STEP-130"
  :evidence-hash "ce1d8d69d56813fc30df1f1d8f073a7e33f5d91d2cce6db27d78fcc143847f83"
  :supporting-facts ("DM3-00198")
)
(prohibition
  :id "DM4C-00280"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "ただし、LLM の出力や外部システムの応答が非決定的である場合、入力が同じという理由だけで同一結果が再現されると保証してはならない"
  :evidence-phrase "ただし、LLM の出力や外部システムの応答が非決定的である場合、入力が同じという理由だけで同一結果が再現されると保証してはならない"
  :hook (hook "DM4C-00280")
  :source-step "STEP-152"
  :evidence-hash "9a7ec12c3e0c8573937b307ebbfb465237d28a3aa71b911f33fcccbd75d59ec1"
  :supporting-facts ("DM3-00249")
)
(prohibition
  :id "DM4C-00282"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "ただし、外部システムが Fencing Token を検証しない場合、Token の存在だけで古い Worker の外部効果を防止できると主張してはならない"
  :evidence-phrase "ただし、外部システムが Fencing Token を検証しない場合、Token の存在だけで古い Worker の外部効果を防止できると主張してはならない"
  :hook (hook "DM4C-00282")
  :source-step "STEP-152"
  :evidence-hash "131bd6e4f16c71982cae149b35a743021977e1583669a995dfae7cbbef2637e8"
  :supporting-facts ("DM3-00247")
)
(prohibition
  :id "DM4C-00284"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "イベント生成主体が `EVENT_EMITTED` と報告した場合も、独立した受信証拠がなければ、収集側にイベントが到達したことを確定してはならない"
  :evidence-phrase "イベント生成主体が `EVENT_EMITTED` と報告した場合も、独立した受信証拠がなければ、収集側にイベントが到達したことを確定してはならない"
  :hook (hook "DM4C-00284")
  :source-step "STEP-213"
  :evidence-hash "a7a2b14317a19ce757556ca01bf0a2e618852ebae5800ee1d0a0bb8143d0498e"
  :supporting-facts ("DM3-00388")
)
(requirement
  :id "DM4C-00285"
  :class "I7 Determinism"
  :enforcement compile_time_enforceable
  :predicate must
  :assertion "システムは、Commit が論理的に確定する `Linearization Point` を定義しなければならない"
  :evidence-phrase "システムは、Commit が論理的に確定する `Linearization Point` を定義しなければならない"
  :hook (hook "DM4C-00285")
  :source-step "STEP-192"
  :evidence-hash "207202a12d01516f82a12d94e8913151e97432437c687277f6b7853f47978a6c"
  :supporting-facts ("DM3-00340")
)
(prohibition
  :id "DM4C-00286"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "システム全体の単一の正常性フラグだけで、すべての操作を許可してはならない"
  :evidence-phrase "システム全体の単一の正常性フラグだけで、すべての操作を許可してはならない"
  :hook (hook "DM4C-00286")
  :source-step "STEP-69"
  :evidence-hash "120000ff1ed3d1357d68773585cb29b94bf82911374fc09b85876d600d919217"
  :supporting-facts ("DM3-00106")
)
(requirement
  :id "DM4C-00287"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate must
  :assertion "ストレージの種類、データベース、オブジェクトストア、ファイルシステム、分散レプリケーション方式は実装依存とする。実装方式にかかわらず、論理的な参照整合性と証拠の権限境界は維持しなければならない"
  :evidence-phrase "ストレージの種類、データベース、オブジェクトストア、ファイルシステム、分散レプリケーション方式は実装依存とする。実装方式にかかわらず、論理的な参照整合性と証拠の権限境界は維持しなければならない"
  :hook (hook "DM4C-00287")
  :source-step "STEP-158"
  :evidence-hash "d2de06388d13847ac595dc484f0830632991971441b0b5d1e1db4334b37e0728"
  :supporting-facts ("DM3-00264")
)
(prohibition
  :id "DM4C-00290"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "一つの主体が複数権限を保持すること自体を一律禁止するのではなく、権限の重複が存在する場合は、そのリスク、承認条件、監査証拠を明示する"
  :evidence-phrase "一つの主体が複数権限を保持すること自体を一律禁止するのではなく、権限の重複が存在する場合は、そのリスク、承認条件、監査証拠を明示する"
  :hook (hook "DM4C-00290")
  :source-step "STEP-155b"
  :evidence-hash "93daa90ed12c3a70d650a078e89d890b34ddb5c23825e28bae939b0f9b9d40f6"
  :supporting-facts ("DM3-00260")
)
(prohibition
  :id "DM4C-00295"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "伝播先の一部が利用不能、応答不明、または競合状態の場合、システムは全対象の伝播が完了したと報告してはならない"
  :evidence-phrase "伝播先の一部が利用不能、応答不明、または競合状態の場合、システムは全対象の伝播が完了したと報告してはならない"
  :hook (hook "DM4C-00295")
  :source-step "STEP-125"
  :evidence-hash "a1c981d1196b6c6eb80078114f6a77fc8c9a10434b0affd813d82e8cd9405055"
  :supporting-facts ("DM3-00159")
)
(prohibition
  :id "DM4C-00299"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "再認可を複数回取得したこと、あるいは同じ再認可を複数の実行主体が参照できることだけを理由として、複数の Recovery 実行を許可してはならない"
  :evidence-phrase "再認可を複数回取得したこと、あるいは同じ再認可を複数の実行主体が参照できることだけを理由として、複数の Recovery 実行を許可してはならない"
  :hook (hook "DM4C-00299")
  :source-step "STEP-125"
  :evidence-hash "8c78afc3ef16a36e2d334e03714c0a69530a49749b229749595bd84374a74ffb"
  :supporting-facts ("DM3-00163")
)
(prohibition
  :id "DM4C-00301"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "冪等性キーの一致だけで、すべての外部システムが重複実行を防止したとみなしてはならない"
  :evidence-phrase "冪等性キーの一致だけで、すべての外部システムが重複実行を防止したとみなしてはならない"
  :hook (hook "DM4C-00301")
  :source-step "STEP-128"
  :evidence-hash "1fdcb0feb54e8b6bc601f41d86ef4a062023c9fab42e94a1b73ea6b96cb2656b"
  :supporting-facts ("DM3-00181")
)
(prohibition
  :id "DM4C-00302"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "分散システムにおける次の処理を、単一の原子的操作と仮定してはならない"
  :evidence-phrase "分散システムにおける次の処理を、単一の原子的操作と仮定してはならない"
  :hook (hook "DM4C-00302")
  :source-step "STEP-151"
  :evidence-hash "ec96f14b3acc25f2148930b0d24f34fe4d4a4534619464544d61ac5ad9cc167f"
  :supporting-facts ("DM3-00244")
)
(prohibition
  :id "DM4C-00303"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "分散システム全体での原子的な失効を、実装証拠なしに仮定してはならない。失効の伝播遅延、未応答 Consumer、停止できない In-flight 操作について、明示的なリスク評価と封じ込め条件を必要とする"
  :evidence-phrase "分散システム全体での原子的な失効を、実装証拠なしに仮定してはならない。失効の伝播遅延、未応答 Consumer、停止できない In-flight 操作について、明示的なリスク評価と封じ込め条件を必要とする"
  :hook (hook "DM4C-00303")
  :source-step "STEP-153"
  :evidence-hash "68dc64906ad3b0c26745b5794dc3fa9b1cb86cb4dbccd0d2ae09e7e7337a2803"
  :supporting-facts ("DM3-00252")
)
(requirement
  :id "DM4C-00305"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate must
  :assertion "単一 Writer を論理的に宣言するだけでは十分ではない。旧 Writer が実際に Commit を行えないことを、システムの権限境界で強制しなければならない"
  :evidence-phrase "単一 Writer を論理的に宣言するだけでは十分ではない。旧 Writer が実際に Commit を行えないことを、システムの権限境界で強制しなければならない"
  :hook (hook "DM4C-00305")
  :source-step "STEP-206"
  :evidence-hash "ae743b155da9fb70d8e7bab76a6205b291da056619b6854695e36e49f58a3ab1"
  :supporting-facts ("DM3-00370")
)
(requirement
  :id "DM4C-00306"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must
  :assertion "単一障害点の存在を検出した場合、その存在だけを理由にシステム全体を不適合と断定する必要はない。ただし、その障害点が失われた際の検出能力、影響範囲、Fail-Safe動作、復旧可能性を明示しなければならない"
  :evidence-phrase "単一障害点の存在を検出した場合、その存在だけを理由にシステム全体を不適合と断定する必要はない。ただし、その障害点が失われた際の検出能力、影響範囲、Fail-Safe動作、復旧可能性を明示しなければならない"
  :hook (hook "DM4C-00306")
  :source-step "STEP-156"
  :evidence-hash "0ba1d15a640f60b8ed46a0fd75d95440b068bf0c47685154c8e71cd3c95e566b"
  :supporting-facts ("DM3-00263")
)
(prohibition
  :id "DM4C-00307"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "受理状態の更新に Canonical Commit が必要な場合、権限ある主体が Commit Protocol を通じて実施する。ローカルの受理キャッシュだけを変更して、正規の受理状態も変更されたとみなしてはならない"
  :evidence-phrase "受理状態の更新に Canonical Commit が必要な場合、権限ある主体が Commit Protocol を通じて実施する。ローカルの受理キャッシュだけを変更して、正規の受理状態も変更されたとみなしてはならない"
  :hook (hook "DM4C-00307")
  :source-step "STEP-118"
  :evidence-hash "3fc2972ed097c07c8329243f4fc83c13b12f6ab670ef15a1dd2074b25ecdf89d"
  :supporting-facts ("DM3-00036")
)
(prohibition
  :id "DM4C-00308"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "各成果物は、対象スコープ、入力スナップショット、規則版、証拠、生成主体、実行状態、内容ダイジェストに束縛する。成果物名を採用したことだけで、実ファイルやスキーマが存在するとみなしてはならない"
  :evidence-phrase "各成果物は、対象スコープ、入力スナップショット、規則版、証拠、生成主体、実行状態、内容ダイジェストに束縛する。成果物名を採用したことだけで、実ファイルやスキーマが存在するとみなしてはならない"
  :hook (hook "DM4C-00308")
  :source-step "STEP-119"
  :evidence-hash "e204c2a3a67e901959e5242d168e0b3351030680f86222f19cf01de1da6389c2"
  :supporting-facts ("DM3-00037")
)
(prohibition
  :id "DM4C-00310"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "同一主体でも、権限・用途・期間・対象範囲によって評価は異なり得る。したがって、対象主体に対する一つの総合的な `TRUSTED=true` を、すべての用途へ無条件に適用してはならない"
  :evidence-phrase "同一主体でも、権限・用途・期間・対象範囲によって評価は異なり得る。したがって、対象主体に対する一つの総合的な `TRUSTED=true` を、すべての用途へ無条件に適用してはならない"
  :hook (hook "DM4C-00310")
  :source-step "STEP-57"
  :evidence-hash "f3120d06f23438ea8c240625ab819633c6b8f9749c340e65746908bbba44d078"
  :supporting-facts ("DM3-00082")
)
(prohibition
  :id "DM4C-00316"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "外部システムから結果を取得できない場合、実行状態を `FAILED` または `NOT_EXECUTED` と推定してはならない"
  :evidence-phrase "外部システムから結果を取得できない場合、実行状態を `FAILED` または `NOT_EXECUTED` と推定してはならない"
  :hook (hook "DM4C-00316")
  :source-step "STEP-128"
  :evidence-hash "e5bf6ff490132320d49ffa09fa0f03a4db83c41e3ae8a3d468f9fa9f86ee33c1"
  :supporting-facts ("DM3-00177")
)
(prohibition
  :id "DM4C-00317"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "外部システムが効果の確認を保証しない場合、その保証範囲を明示する。確認できない効果を、ローカル成功応答のみで確定してはならない"
  :evidence-phrase "外部システムが効果の確認を保証しない場合、その保証範囲を明示する。確認できない効果を、ローカル成功応答のみで確定してはならない"
  :hook (hook "DM4C-00317")
  :source-step "STEP-129"
  :evidence-hash "c6f04d144a609d324eaed30d47014d793032b0644ecad6a9c5608c19e95f5203"
  :supporting-facts ("DM3-00190")
)
(prohibition
  :id "DM4C-00318"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "外部システムが実行結果を返さない場合、ローカルのプロセス終了だけで外部操作の成否を確定してはならない"
  :evidence-phrase "外部システムが実行結果を返さない場合、ローカルのプロセス終了だけで外部操作の成否を確定してはならない"
  :hook (hook "DM4C-00318")
  :source-step "STEP-145"
  :evidence-hash "ee9cad58468f4254e0e80fc7e172028029fad11907e969f3ffa7f080fffe79e4"
  :supporting-facts ("DM3-00233")
)
(invariant
  :id "DM4C-00320"
  :class "I3 Authority"
  :enforcement runtime_enforced
  :predicate authorize
  :assertion "定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験"
  :evidence-phrase "定義候補：主体別権限、認可結果、Commit 状態遷移、GATED 境界、対象への認可束縛、不変条件、受入試験"
  :hook (hook "DM4C-00320")
  :source-step "STEP-28"
  :evidence-hash "a0b91127cdd08cd78f08678e3a3139555e2146d3b69d17c137542cf9d51eff51"
  :supporting-facts ("DM3-00055")
)
(prohibition
  :id "DM4C-00321"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "実行主体が「解除した」と報告したことだけで `RESET_EFFECT_VERIFIED` にしてはならない"
  :evidence-phrase "実行主体が「解除した」と報告したことだけで `RESET_EFFECT_VERIFIED` にしてはならない"
  :hook (hook "DM4C-00321")
  :source-step "STEP-133"
  :evidence-hash "a8262a0a7f06d5e659f6dfd316b26bc62e77a772fe3c003946d79e4028c0362e"
  :supporting-facts ("DM3-00201")
)
(prohibition
  :id "DM4C-00322"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "実装では複数の役割を同一コンポーネントに配置できる。ただし、独立検証が必須の対象について、実行主体の自己申告を独立検証と同一視してはならない"
  :evidence-phrase "実装では複数の役割を同一コンポーネントに配置できる。ただし、独立検証が必須の対象について、実行主体の自己申告を独立検証と同一視してはならない"
  :hook (hook "DM4C-00322")
  :source-step "STEP-129"
  :evidence-hash "a0e628011b4934058ab3d3e24f4d4c52fb7e1cb4ba7ec16d9feb71e1692c6cdf"
  :supporting-facts ("DM3-00189")
)
(prohibition
  :id "DM4C-00325"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "対象範囲は、明示的な Execution Scope Registry と依存関係スナップショットによって確定する。未登録の外部システムや観測不能な副作用が存在する可能性を、対象外として黙って除外してはならない"
  :evidence-phrase "対象範囲は、明示的な Execution Scope Registry と依存関係スナップショットによって確定する。未登録の外部システムや観測不能な副作用が存在する可能性を、対象外として黙って除外してはならない"
  :hook (hook "DM4C-00325")
  :source-step "STEP-128"
  :evidence-hash "8927b0a5902d18be4bc8d9cbc5945fead216a3d67437f411ac606e757b62c208"
  :supporting-facts ("DM3-00176")
)
(prohibition
  :id "DM4C-00326"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "対象集合の完全性が不明な場合、評価済み対象だけの結果をシステム全体の完全なリスク評価として提示してはならない"
  :evidence-phrase "対象集合の完全性が不明な場合、評価済み対象だけの結果をシステム全体の完全なリスク評価として提示してはならない"
  :hook (hook "DM4C-00326")
  :source-step "STEP-134"
  :evidence-hash "7d055da7a9251e7a22b1f9e2ee5e9ef9f3debfd04f2a928b5945b9d15f23da50"
  :supporting-facts ("DM3-00208")
)
(prohibition
  :id "DM4C-00328"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "復旧によって新しいワーカーを割り当てても、旧ワーカーが停止したとは限らない。したがって、ワーカーのプロセス停止を安全性の唯一の根拠にしてはならない"
  :evidence-phrase "復旧によって新しいワーカーを割り当てても、旧ワーカーが停止したとは限らない。したがって、ワーカーのプロセス停止を安全性の唯一の根拠にしてはならない"
  :hook (hook "DM4C-00328")
  :source-step "STEP-203"
  :evidence-hash "ec1f1b3fba094ec44992e6675e36086c601ae4f2e05edcf7809ee87b013365a9"
  :supporting-facts ("DM3-00361")
)
(prohibition
  :id "DM4C-00331"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "日時フィールドは、情報源が提供する事実と、監査システムが観測した事実を混同してはならない"
  :evidence-phrase "日時フィールドは、情報源が提供する事実と、監査システムが観測した事実を混同してはならない"
  :hook (hook "DM4C-00331")
  :source-step "STEP-151"
  :evidence-hash "57327814abd9fb44fe8569f59c12d015d7a9e5271585fff816fbcbebc855ec1b"
  :supporting-facts ("DM3-00245")
)
(prohibition
  :id "DM4C-00332"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない"
  :evidence-phrase "暗号方式、鍵、信頼ルート、時刻証拠が不明な場合、その不確実性を保存する。欠落した時刻や信頼情報を、ファイルの更新時刻やシステム時刻で黙って代用してはならない"
  :hook (hook "DM4C-00332")
  :source-step "STEP-209"
  :evidence-hash "5695110aa1d000a1d217e57abf155b4ef7885a425610247025a6dd5fec1a0069"
  :supporting-facts ("DM3-00379")
)
(prohibition
  :id "DM4C-00333"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "有限グラフ上の単純な経路探索だけでは、運用上の到達可能性を確定できない場合がある。ガードが時間、外部システム、可変ポリシー、資源競合、権限の有効期間に依存する場合、その制約を評価しない限り `OPERATIONALLY_REACHABLE` と確定してはならない"
  :evidence-phrase "有限グラフ上の単純な経路探索だけでは、運用上の到達可能性を確定できない場合がある。ガードが時間、外部システム、可変ポリシー、資源競合、権限の有効期間に依存する場合、その制約を評価しない限り `OPERATIONALLY_REACHABLE` と確定してはならない"
  :hook (hook "DM4C-00333")
  :source-step "STEP-71"
  :evidence-hash "97a34899314cd6d358714159181aeb80c98684775dff30e7fdf327876276c55a"
  :supporting-facts ("DM3-00110")
)
(prohibition
  :id "DM4C-00335"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "未確定の境界条件： 特定の Audit Evidence が Commit 前提条件となるシステムでは、その証拠の永続化を Commit Protocol にどう結び付けるかを別途定義する。Telemetry 一般の可用性要件から推定してはならない"
  :evidence-phrase "未確定の境界条件： 特定の Audit Evidence が Commit 前提条件となるシステムでは、その証拠の永続化を Commit Protocol にどう結び付けるかを別途定義する。Telemetry 一般の可用性要件から推定してはならない"
  :hook (hook "DM4C-00335")
  :source-step "STEP-35"
  :evidence-hash "e7f8dac75009eb3256da11494d07203a43ff415a5b7393691664eed00adca1a8"
  :supporting-facts ("DM3-00058")
)
(invariant
  :id "DM4C-00337"
  :class "I3 Authority"
  :enforcement compile_time_enforceable
  :predicate authorize
  :assertion "未解決：正式なイベント型一覧、権限主体のモデル、状態述語の形式言語、互換性判定の完全な規則、アダプターの信頼境界"
  :evidence-phrase "未解決：正式なイベント型一覧、権限主体のモデル、状態述語の形式言語、互換性判定の完全な規則、アダプターの信頼境界"
  :hook (hook "DM4C-00337")
  :source-step "STEP-26"
  :evidence-hash "400be5f66cdc5020111a090acf45c7ddb90b9f609508e7f71faf0df7a4d243f1"
  :supporting-facts ("DM3-00054")
)
(prohibition
  :id "DM4C-00341"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "本契約は、履歴のリプレイを正規履歴の書換えと同一視しません。また、決定的な再構築が成功したことだけで、外部システムの状態まで復元されたと主張することを禁止します"
  :evidence-phrase "本契約は、履歴のリプレイを正規履歴の書換えと同一視しません。また、決定的な再構築が成功したことだけで、外部システムの状態まで復元されたと主張することを禁止します"
  :hook (hook "DM4C-00341")
  :source-step "STEP-178"
  :evidence-hash "5d9e3c46b48437dfab53fb8a746d51ef0ae49a78ab12d5ac12f46392f770d405"
  :supporting-facts ("DM3-00320")
)
(prohibition
  :id "DM4C-00343"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "検証主体は結果を報告できるが、独立検証の実施だけを根拠に Canonical History を変更してはならない"
  :evidence-phrase "検証主体は結果を報告できるが、独立検証の実施だけを根拠に Canonical History を変更してはならない"
  :hook (hook "DM4C-00343")
  :source-step "STEP-208"
  :evidence-hash "c8c6da7641d14a128ec6ba29f06256e3b5a0b8775025eb8e8c981f119dc196cc"
  :supporting-facts ("DM3-00375")
)
(prohibition
  :id "DM4C-00347"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "照合に成功した主体が、残留リスクを自動的に受容したり、Recovery 再入場を承認したりしてはならない"
  :evidence-phrase "照合に成功した主体が、残留リスクを自動的に受容したり、Recovery 再入場を承認したりしてはならない"
  :hook (hook "DM4C-00347")
  :source-step "STEP-128"
  :evidence-hash "c1fe9244f6604d41119a7aa0590c1c39f1e25a611de334660338b390b3721a83"
  :supporting-facts ("DM3-00180")
)
(prohibition
  :id "DM4C-00348"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "特に `ATOMIC_SCOPE` は、対象 Scope 内の原子的適用が保証される場合にのみ選択可能とする。複数の独立した外部システムをまたぐ操作を、名称だけで原子的とみなしてはならない"
  :evidence-phrase "特に `ATOMIC_SCOPE` は、対象 Scope 内の原子的適用が保証される場合にのみ選択可能とする。複数の独立した外部システムをまたぐ操作を、名称だけで原子的とみなしてはならない"
  :hook (hook "DM4C-00348")
  :source-step "STEP-211"
  :evidence-hash "8fd104693454155b8b469f77f1e6926a11004c231f84e8a4cec7b3cd35667fee"
  :supporting-facts ("DM3-00383")
)
(prohibition
  :id "DM4C-00350"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "状態遷移には、遷移元・遷移先・実行主体・判定根拠・証拠参照・対象バージョンを記録する。状態の変更だけで過去の監査記録を上書きしてはならない"
  :evidence-phrase "状態遷移には、遷移元・遷移先・実行主体・判定根拠・証拠参照・対象バージョンを記録する。状態の変更だけで過去の監査記録を上書きしてはならない"
  :hook (hook "DM4C-00350")
  :source-step "STEP-218a"
  :evidence-hash "c8a5eff7f63fd56dec5902ac9b1c9560d9c1b8c48d8d921bd491e4f4d5260002"
  :supporting-facts ("DM3-00401")
)
(prohibition
  :id "DM4C-00358"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "耐久性保証は、実際のストレージ・ファイルシステム・同期 API・ハードウェア構成の保証に基づいて定義する。これらの保証が未確認の場合、`DURABLE` を宣言してはならない"
  :evidence-phrase "耐久性保証は、実際のストレージ・ファイルシステム・同期 API・ハードウェア構成の保証に基づいて定義する。これらの保証が未確認の場合、`DURABLE` を宣言してはならない"
  :hook (hook "DM4C-00358")
  :source-step "STEP-192"
  :evidence-hash "61da8552bde6c702b633b9163f72fef781d3bd184a97a34ba564f86ce98c4b8f"
  :supporting-facts ("DM3-00341")
)
(prohibition
  :id "DM4C-00359"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。具体的な分離要件が未確定の場合は、既存の権限・セキュリティ契約との整合を確認する"
  :evidence-phrase "職務分離が要求される場合、単一主体による全工程の実行を許可してはならない。具体的な分離要件が未確定の場合は、既存の権限・セキュリティ契約との整合を確認する"
  :hook (hook "DM4C-00359")
  :source-step "STEP-102"
  :evidence-hash "0d3e31bc601a31fe5a011f2c939c0b33983e20e5800e49b9f18d287a24c8651b"
  :supporting-facts ("DM3-00006")
)
(prohibition
  :id "DM4C-00361"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "裁定権限が未確定の場合、監査システムは優先順位を創作してはならない"
  :evidence-phrase "裁定権限が未確定の場合、監査システムは優先順位を創作してはならない"
  :hook (hook "DM4C-00361")
  :source-step "STEP-54"
  :evidence-hash "89b196199013c3122931631110066405516ebec941b768f77b1a8c5b959cb18c"
  :supporting-facts ("DM3-00077")
)
(prohibition
  :id "DM4C-00364"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "複数の権限を同一主体に付与する場合は、許可された範囲とリスク評価を明示する。職務分離が必須とされた操作では、同一主体による自己承認を許可してはならない"
  :evidence-phrase "複数の権限を同一主体に付与する場合は、許可された範囲とリスク評価を明示する。職務分離が必須とされた操作では、同一主体による自己承認を許可してはならない"
  :hook (hook "DM4C-00364")
  :source-step "STEP-159"
  :evidence-hash "429488e3b9ae0fcd81892014ba09df0fdce1f97dbefedae6c9c66b310eb1d2e4"
  :supporting-facts ("DM3-00267")
)
(prohibition
  :id "DM4C-00366"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "認可の無効化要求が発行されたことだけで、対象システムが当該認可を拒否する状態になったと判断してはならない"
  :evidence-phrase "認可の無効化要求が発行されたことだけで、対象システムが当該認可を拒否する状態になったと判断してはならない"
  :hook (hook "DM4C-00366")
  :source-step "STEP-88"
  :evidence-hash "8b16239162e2db5d75aab3b75da842793e4b930d08f452626b10eb2a53c7eb1b"
  :supporting-facts ("DM3-00145")
)
(prohibition
  :id "DM4C-00371"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "部分レコードの切り捨てや隔離を行う場合、対象バイト範囲、操作理由、実施主体、前後のダイジェスト、復旧判断を記録する。復旧により既存のCanonical Eventを黙って変更してはならない"
  :evidence-phrase "部分レコードの切り捨てや隔離を行う場合、対象バイト範囲、操作理由、実施主体、前後のダイジェスト、復旧判断を記録する。復旧により既存のCanonical Eventを黙って変更してはならない"
  :hook (hook "DM4C-00371")
  :source-step "STEP-170"
  :evidence-hash "540bed9df0021ed4a61d8ce741381e37011f64bc5d84d09c9a557e67fe8b6a29"
  :supporting-facts ("DM3-00302")
)
(prohibition
  :id "DM4C-00372"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "部分起動は、未検証のシステムを通常運転として扱うための例外ではない。公開される能力、禁止される操作、状態遷移、監査要件を別途定義する必要がある"
  :evidence-phrase "部分起動は、未検証のシステムを通常運転として扱うための例外ではない。公開される能力、禁止される操作、状態遷移、監査要件を別途定義する必要がある"
  :hook (hook "DM4C-00372")
  :source-step "STEP-37"
  :evidence-hash "d6680babdaba6e62c8270a1fb35bbf8e752e65920d31c0422e457b082f213d79"
  :supporting-facts ("DM3-00059")
)
(prohibition
  :id "DM4C-00373"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "重大度の語彙、異常の解除条件、判定権限は別の規範定義が必要であり、上記の `UNASSESSED` 等を既存システムの実在状態とみなしてはならない"
  :evidence-phrase "重大度の語彙、異常の解除条件、判定権限は別の規範定義が必要であり、上記の `UNASSESSED` 等を既存システムの実在状態とみなしてはならない"
  :hook (hook "DM4C-00373")
  :source-step "STEP-162b"
  :evidence-hash "5f63d7aa93d1cdf52d274ff73853cb1fa759ffa8cbe0d817da761d9bfab487b8"
  :supporting-facts ("DM3-00287")
)
(prohibition
  :id "DM4C-00376"
  :class "I4 Safety"
  :enforcement runtime_enforced
  :predicate must_not
  :assertion "高影響の修復について、提案者と承認者を分離すべきかどうかをポリシーで定義する。権限分離が必要な操作で同一主体による自己承認を許可してはならない"
  :evidence-phrase "高影響の修復について、提案者と承認者を分離すべきかどうかをポリシーで定義する。権限分離が必要な操作で同一主体による自己承認を許可してはならない"
  :hook (hook "DM4C-00376")
  :source-step "STEP-158"
  :evidence-hash "fed13199e0642ae3a5a2c8287c9c20bb7bc80c7ec765243de33697d9971b2be6"
  :supporting-facts ("DM3-00265")
)
