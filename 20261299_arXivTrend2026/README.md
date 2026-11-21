# math.OCの2-gram件数TOP100

通常の成果物は[summary.md](results/2026-10-rolling12-math-oc/summary.md)と、その中のPNG2枚。
summaryにはランキングの作成方法と図の読み方を記し、生のランキング表や文脈調査は載せない。

- `corpus_volume.png`: 2020年以降の月別の対象論文数だけ。
- `selected_changes.png`: 直近12か月の件数TOP100。25語ずつ横に並べた縦棒グラフを4段にし、直前12か月からの件数差を重ねる。

今回の期間は直近2025年11月〜2026年10月と、直前2024年11月〜2025年10月。
割合、減少語ランキング、年間ランキング、文脈調査は通常処理から外した。

## 実行

既存環境を使い、リポジトリルートから実行する。通信・インストールはしない。

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/run_analysis.py
```

設定は`run_analysis.py`の入力・出力・終了月、`compact_analysis.py`の`TOP=100`と`MIN_DOCUMENTS=20`。
図とsummaryは毎回再生成するので、生成したsummaryに手書きのメモを保存しない。
取得済みXML・JSONL・取得記録は変更しない。

## 条件

1. 主分類math.OC。副分類eess.SYなどによる追加除外はしない。
2. 題名または要旨に`paper_filter.py`の指定語句があれば論文を除外する。この1条件で対象を選別する。
   `control`・`system`・`stability`・`Lyapunov`単独は除外語にしない。
3. 要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。
   推定単数形が採用コーパスに存在するときだけ対応を作り、analysis・biasなどを保護する。
   non-convexはnonconvexとして否定を保持する。同義語全般やstrongly convexとstrong convexityは統合しない。
4. 隣接する2語を数え、同一論文内の反復と異表記はまとめて1件にする。
   前処理で単語を削除して新しい隣接関係は作らない。
5. `generic_expressions.py`の一般表現・定型句を除く。
6. 直近12か月で20論文以上に出現した候補から、直近件数の降順でTOP100を採用する。同数は語句の辞書順。
7. 同じ語の直前12か月の件数を引いて、棒に件数差を重ねる。増減の方向では選定しない。

これらは編集可能な語句ルールで、完全な意味分類や形態素解析ではない。
背景説明の制御系語句でも論文が落ち、指定語を書かない制御論文は残る。
件数は論文全体の増加や文章の書き方にも影響される。

## 構成と確認用データ

| ファイル | 役割 |
| --- | --- |
| `run_analysis.py` | 入力・期間の設定と実行入口 |
| `compact_analysis.py` | 対象選別、件数集計、TOP100、summaryと監査記録 |
| `snapshot_io.py` | JSONL読込、初回投稿日、比較する12か月の定義 |
| `paper_filter.py` | 題名・要旨の制御系語句による除外 |
| `text_features.py` / `term_normalization.py` | 基本前処理と表記統合 |
| `generic_expressions.py` | 一般表現の除外 |
| `plot_overview.py` | PNG2枚 |
| `fetch_metadata.py` | API取得。通常の集計では実行しない |

出力先は`results/2026-10-rolling12-math-oc/`。
読み物はsummaryと図に絞り、再現・監査に必要な次のデータも残す。

- `top100.csv`: 図と同じ100語、直近件数、直前件数、件数差。
- `selection_audit.csv`: 最低出現数を満たす候補と、一般表現の除外理由・採否。
- `excluded_papers.csv`: 除外した論文と一致した制御系語句。
- `compact_manifest.json`: 入力・コードのハッシュ、条件、単複形辞書、月別件数。

旧コード・旧計画・文脈調査・題名選別の試行結果は`legacy/`に退避した。
旧コードは保管用であり、現在の実行・テスト対象ではない。通常のコードはlegacyをimportしない。

## 検証

```powershell
New-Item -ItemType Directory -Path tmp -Force | Out-Null
uv run --offline --no-sync --no-python-downloads pytest -q -p no:cacheprovider --basetemp tmp/arxivtrend-top100-tests 20261299_arXivTrend2026/test_compact_analysis.py 20261299_arXivTrend2026/test_snapshot_io.py 20261299_arXivTrend2026/test_paper_filter.py 20261299_arXivTrend2026/test_term_normalization.py 20261299_arXivTrend2026/test_fetch_metadata.py
```

件数差がマイナスでも件数上位なら採用すること、論文内の重複除外、表記統合、文章による除外を合成データで確認する。
取得済みデータは保存API応答と照合する。独立した外部資料との収録件数の照合はしていない。

## 後日の取得手順

以下は将来の手順であり、今回実行するものではない。

1. [arXiv API仕様](https://info.arxiv.org/help/api/user-manual.html) と
   [利用規約](https://info.arxiv.org/help/api/tou.html) を実行時点で確認する。
2. `fetch_metadata.py`の`USER_AGENT`にプロジェクト名と実際の連絡先を記入する。
   `START_YEAR=2020`、`END_MONTH`、未使用の`OUTPUT`を設定する。
   既定の`END_MONTH="2026-10"`は暫定値。
3. 最初は短い期間で入力品質を確認し、問題がなければ2020年以降を取得する。
   試行と本取得には別の保存先を使う。同時に複数の取得処理を走らせない。
4. リポジトリルートから実行する。

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/fetch_metadata.py
```

ここで`uv`の`--offline`が制限するのは環境管理用の通信であり、実行したPythonのAPI通信は別。
このコマンドを実行するとarXivへの取得が始まる。

取得先には次のファイルを保存する。

| ファイル | 内容 |
| --- | --- |
| `pages/*.xml` | APIの生応答。検索にはcross-listも含まれる |
| `snapshot.jsonl` | 主分類がmath.OCの論文だけを残したメタデータ |
| `download_manifest.json` | 取得条件、時刻、月別件数、ハッシュ、正常完了の記録 |
| `download_config.json` | 再開時に取り違えないための取得条件 |

APIの`published`を初回投稿日時として保存し、titleとabstractは取得時点のものを使う。
JSONLは1行1論文のJSONで、既存のKaggle形式リーダーに合わせて正規化している。
`versions`には初回投稿日時を収めるが、過去の文章や改訂履歴を取得した意味ではない。
PDFの取得はしない。

## 取得の途中再開

同じ`OUTPUT`、`START_YEAR`、`END_MONTH`のまま、同じ取得コマンドを実行する。
旧コードで途中停止した保存先にも対応する。ファイルを削除する必要はない。

- 保存済みXMLの総件数と実件数、ページ位置をローカルで検査する。
- 完了した月はAPI通信なしで再利用し、途中の月は足りないページから取得する。
- 月ごとに再利用ページ数、新規ページ数、採用したmath.OC論文数を表示する。
- 壊れたXMLは取り直し、元ファイルは`pages/archive/`に残す。

既定は`CHECK_CACHED_COUNTS=False`で、保存済みの月についてAPIへの再照会を行わない。
API側の現在の総件数とも照合したい場合は`True`にする。
その場合、保存済みページがある各月について`max_results=1`で総件数を確認し、
同じなら本文ページを再取得しない。違う月は旧ページを退避して、その月だけ取り直す。
件数が同じままの内容・IDの変更までは検出できず、完全な同期を保証する設定ではない。
この照合にもリクエストごとの待機があるため、通常の途中再開は`False`の方が速い。
再開中に総件数の不一致で停止した場合は、`True`にして再実行する。

JSONLは保存済みXMLも含めて`.part`へ組み直し、全期間の完了時に置き換える。
既存JSONLへの追記ではないため、再開で論文が重複しない。
途中停止しても以前のJSONLを残し、次回は生のXMLから再構築する。
前回の正常完了記録があればそれも残るため、今回の完了は新しい完了時刻とハッシュで確認する。
取得範囲やページサイズを変える場合は、別の保存先を使う。
保存済みページの最古・最新のファイル更新時刻も記録するが、個々のAPI取得時刻の厳密な復元ではない。
