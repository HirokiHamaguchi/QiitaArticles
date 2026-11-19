# math.OCの話題の変化を調べる準備

2026年Advent Calendar向けの分析計画とコード。
主分類がmath.OCの論文について、完成済みの直近12か月と直前12か月を比較する。
2020年以降の推移を残し、abstractを主分析、titleを補助とする。
詳しい判断とスナップショットの説明は [PLAN.md](PLAN.md) を参照。

今回行うのはコードと計画の準備、既存環境の軽い合成テストまで。
データ取得、本分析、環境構築は実行しない。版別の文章復元も行わない。

## 構成

| ファイル | 役割 |
| --- | --- |
| `fetch_metadata.py` | API取得、主分類確認、生応答と分析用スナップショットの保存 |
| `text_features.py` | 数式除外、保守的な正規化、論文内で重複を除いたn-gram |
| `trend_analysis.py` | SQLite集計、12か月比較、CSV出力、元論文の抽出 |
| `table_labels.py` | CSVの日本語列名と読み込み |
| `run_analysis.py` | 分析用の定数と`main()` |
| `plot_trends.py` | 日本語のPNG・SVG |
| `test_*.py` | 合成データと模擬API応答だけのテスト |

既存環境のPython、Requests、Matplotlib、pytestを使う。
追加依存や環境構築は不要。スクリプトのimportだけでは通信や分析を開始しない。
ネットワークアクセスするのは取得スクリプトの`main()`を実行した場合だけ。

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

## 後日の集計手順

1. 月別件数と提供状況を確認し、終了月までの収録が落ち着いているか判断する。
   ページ取得の完了だけでは、公開・索引反映の遅れがないとは判定できない。
2. `run_analysis.py`の`SOURCE`を作成した`snapshot.jsonl`に合わせる。
   `OUTPUT`には未使用の出力先を指定する。
3. `Settings`の`target_year`、`cutoff_month`を最終月に合わせる。
   `complete_through`には収録を確認した日付、`source_note`には取得版・日時と確認根拠を記入する。
   例えば10月末まで確認した場合は`complete_through=date(2026, 10, 31)`。
   `date`を使う際は`from datetime import date`を追加する。
4. `categories=("math.OC",)`、`category_mode="primary"`を維持して実行する。

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/run_analysis.py
```

終了月が2026年10月なら、主比較は2025年11月〜2026年10月と2024年11月〜2025年10月。
補助として、同じ直近期間と2023年11月〜2024年10月も比較する。
2026年1月からの年途中比較は現在の主分析には含めない。

## 出力

CSVは日本語の列名で、表計算ソフトでも読みやすいBOM付きUTF-8。
内部のSQLite列名とJSONの管理用キーは英語を使う。

| 出力 | 内容 |
| --- | --- |
| `corpus.sqlite3` | 抽出論文、フィールド別月別分母、全n-gramの月別出現数 |
| `comparisons.csv` | 直近12か月と1期前・2期前の比較表 |
| `monthly_terms.csv` | 低頻度語も含む再検討用の月別集計 |
| `denominators.csv` | 空欄を除いた要旨・題名別の月別論文数 |
| `category_months.csv` | 主分類ごとの月別採用数。対象の監査用 |
| `manifest.json` | 正常完了と再現用の入力・コード・設定・除外件数 |
| `plots-.../` | PNG・SVG、選定した語句、使用フォントの記録 |

`comparisons.csv`の「対象文章」「連続語数」「比較先(何期前)」で分けて読む。
主分析は「要旨」、主比較は「1」。主な順位は「出現率の差(1万論文当たり)」。
「割合の増減」と「件数の増減」は独立した列で、異なる方向になることもある。
基準期間が0件の倍率は空欄。平滑化した倍率は別の補助列に置く。
既定ではどちらかの比較期間で20論文以上に登場した語句を候補にする。
少数語の独立したランキング、統計検定、同義語統合は実装しない。

月別表に行がない語を0件と扱えるのは、その月の分母が存在する場合だけ。
比較対象の36か月で非空欄論文がない月は停止する。本当に0件の月への対応は未実装。
収録漏れの検出・解釈は月別表の有無だけで済ませない。

元論文の例は、SQLite接続を渡して
`matching_papers(db, "abstract", "convex optimization", "2025-11", "2026-10")`のように抽出できる。
ID順の先頭例であり、無作為な代表標本ではない。

## 後日の描画手順

`plot_trends.py`の`RUN_DIRECTORY`、`FIELD`、`N_GRAM`を設定して実行する。
既定は要旨の2-gramで、出現率の増加と減少の候補を各3件表示する。

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/plot_trends.py
```

日本語フォントは既存のYu Gothic、Meiryoなどから選ぶ。
見つからなければ停止するので、利用可能な日本語フォント名を`FONT_FAMILIES`に指定する。
フォントのインストールや取得は自動では行わない。
SVGは文字を輪郭で保存し、共有先のフォント依存を避ける。
描画先が既に存在する場合も上書きせず停止する。

## 軽い検証

テストは合成論文と模擬Atom応答を使う。実際のAPI通信・データ取得は行わない。
`--basetemp`配下はpytestが管理するため、ユーザーデータを置かない。

```powershell
New-Item -ItemType Directory -Path tmp -Force | Out-Null
uv run --offline --no-sync --no-python-downloads pytest -q -p no:cacheprovider --basetemp tmp/arxivtrend-synthetic-tests 20261299_arXivTrend2026/test_trend_analysis.py 20261299_arXivTrend2026/test_fetch_metadata.py
```

実APIとの疎通、実データの品質、全期間の速度とディスク使用量は未検証。
全語彙の月別計数をSQLiteへバッチ保存するため、メモリよりディスク容量に注意する。
初期の11か月や欠測を含む窓は12か月率を計算せず、図の線を途切れさせる。

公開APIの参考資料:
[Python sqlite3](https://docs.python.org/3.14/library/sqlite3.html)、
[Requests Session](https://requests.readthedocs.io/en/latest/user/advanced/#session-objects)、
[Matplotlib font_manager](https://matplotlib.org/stable/api/font_manager_api.html)。
