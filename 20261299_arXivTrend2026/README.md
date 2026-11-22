# arXivの2026年のトレンドを集計する

## 概要

[arXivの利用規約](https://info.arxiv.org/help/api/tou.html)に則り、
arXivのAPIを使い、指定分類の論文の件数と共起語句を集計する。
また、その結果をもとに、共起クラスター図を生成する。
そして、各クラスターに関して、どのような話題が多かったか、分野としてどのような進展が得られたのかを概観する。

なお、集計等に利用したコードは、[本レポジトリ](todo)に置いてある。

## 対象分類と期間

対象は**主分類math.OCとcs.DS、2020年1月〜2026年10月**。

math.OCとは、最適化・制御・計算数学の分野であり、数理最適化、制御理論、数値解析などが含まれる。
cs.DSとは、データ構造とアルゴリズムの分野であり、データベース、グラフ理論、計算幾何学などが含まれる。

月別件数は以下の通り。

![math.OC 月別件数](results/2026-10-rolling12-math-oc/overview/corpus_volume.png)
![cs.DS 月別件数](results/2026-10-rolling12-cs-ds/overview/corpus_volume.png)

生成AIの影響か、近年は特に件数が急増している。

## 直近のTOP100の変化

以下の手順で、直近のTOP100の変化を集計した。
今回の期間は直近2025年11月〜2026年10月と、直前2024年11月〜2025年10月。

1. 指定分類が主分類の論文だけを使う。
2. math.OCでは題名または要旨に`src/analysis_config.py`の制御系語句があれば除外する。
3. 要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。
4. 隣接する2語を数え、同一論文内の反復と異表記はまとめて1件にする。
5. `src/analysis_config.py`の一般表現・定型句を除く。

結果は以下の通りである。

![math.OC TOP100](results/2026-10-rolling12-math-oc/overview/selected_changes.png)
![cs.DS TOP100](results/2026-10-rolling12-cs-ds/overview/selected_changes.png)

## 共起クラスター図

以下の手順で、共起クラスター図を生成した。

1. 対象期間2025年11月〜2026年10月のTOP100語句を、分類ごとに使う。
2. 上の集計と同じ論文・表記統合を使い、各abstractに各語句があるかを0または1で記録する。
3. 語句の組ごとに、この二値データの相関係数 (φ係数) を計算する。
4. 距離を$1-\phi$として平均連結法で階層クラスタリングし、指定した群数で分ける。
5. クラスター順に相関行列を並べ、樹形図と群の枠を付けたヒートマップを描く。

![math.OC 共起クラスター](results/2026-10-rolling12-math-oc/overview/cooccurrence.png)

![cs.DS 共起クラスター](results/2026-10-rolling12-cs-ds/overview/cooccurrence.png)
