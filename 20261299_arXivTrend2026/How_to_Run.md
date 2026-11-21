# How to Run

[arXiv API仕様](https://info.arxiv.org/help/api/user-manual.html)

[利用規約](https://info.arxiv.org/help/api/tou.html)

## コマンド

取得コマンド (リポジトリルートから):

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/fetch_metadata.py
```

取得完了後の解析:

```powershell
uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/run_analysis.py
```

## 構成と確認用データ

| ファイル | 役割 |
| --- | --- |
| `analysis_config.py` | 取得・集計の分類と期間、集計設定、語句ルール |
| `run_analysis.py` | 実行入口、JSONL読込、対象選別、件数集計、監査記録 |
| `text_processing.py` | 数式除去、表記統合、2-gram抽出、論文・一般表現の除外判定 |
| `plot_overview.py` | PNG2枚 |
| `cluster_top100.py` | 保存済みTOP100と同じ条件で共起を計算し、樹形図付きヒートマップを生成 |
| `fetch_metadata.py` | API取得。通常の集計では実行しない |
