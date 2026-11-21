# arXivの分類別2-gram件数TOP100

対象は**主分類math.OCとcs.DS、2020年1月〜2026年10月**。

[math.OC 月別件数](results/2026-10-rolling12-math-oc/overview/corpus_volume.png)
[math.OC TOP100](results/2026-10-rolling12-math-oc/overview/selected_changes.png)

[cs.DS 月別件数](results/2026-10-rolling12-cs-ds/overview/corpus_volume.png)
[cs.DS TOP100](results/2026-10-rolling12-cs-ds/overview/selected_changes.png)

今回の期間は直近2025年11月〜2026年10月と、直前2024年11月〜2025年10月。

[arXivの利用規約](https://info.arxiv.org/help/api/tou.html)に則り、

## 条件

1. 指定分類が主分類の論文だけを使う。
2. math.OCでは題名または要旨に`analysis_config.py`の制御系語句があれば除外する。
3. 要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。
4. 隣接する2語を数え、同一論文内の反復と異表記はまとめて1件にする。
5. `analysis_config.py`の一般表現・定型句を除く。
