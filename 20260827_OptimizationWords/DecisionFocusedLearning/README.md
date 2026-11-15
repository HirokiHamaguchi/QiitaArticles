# Decision-Focused Learning

文献:

https://nttdocomo-developers.jp/entry/2025/12/17/090000_0

![NTT-Docomo-RandD](NTT-Docomo-RandD.png)

解説:

記事先の画像にある通りだが、予測誤差の最小化ではなく、意思決定の質の最適化をしましょうという話。

標準的なアプローチはPFL。

> まず未知のパラメータを機械学習モデルで予測し，その予測値をソルバーに入力して解を得るという Prediction-focused Learning (PFL) の枠組み

一方で、ここで提案されているのは、DFL。

> 単に機械学習で予測値と真値の距離を縮めるだけでは，必ずしもビジネス上のゴール（目的関数の最適化）に直結しない場合があります．そこで，予測自体の誤差ではなく，最終的な意思決定の質（コスト）を最小化するようにモデルを訓練させる Decision-Focused Learning (DFL) というアプローチが注目されています．DFLのサーベイ論文としてMandi et al. (2024)があります．
