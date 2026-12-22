# How to Run

[arXiv API仕様](https://info.arxiv.org/help/api/user-manual.html)

[利用規約](https://info.arxiv.org/help/api/tou.html)

## コマンド

取得コマンド (リポジトリルートから):

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/fetch_metadata.py
```

取得完了後の解析:

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/analyze.py
```

保存済みの集計結果から、READMEのTOP100表だけを更新:

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/update_top100_table.py
```

TOP100の語句を選び、対象論文のMarkdownリンクをWindowsのクリップボードにコピー:

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/copy_paper_links.py
```

分類と語句を番号で選ぶ。ランキングと同じ対象期間・要旨・表記統合・論文除外を使う。0で終了。

## 構成と確認用データ

| ファイル | 役割 |
| --- | --- |
| `src/analysis_config.py` | 取得・集計の分類と期間、集計設定、語句ルール |
| `src/analysis.py` | JSONL読込、対象選別、件数集計、監査記録 |
| `src/text_processing.py` | 数式除去、表記統合、2-gram抽出、論文・一般表現の除外判定 |
| `src/plot_overview.py` | PNG2枚 |
| `src/clustering.py` | 共起の計算と樹形図付きヒートマップの生成 |
| `src/metadata.py` | API取得。通常の集計では実行しない |
