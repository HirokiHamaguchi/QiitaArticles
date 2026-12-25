# AGD Without Descent

文献:

https://arxiv.org/abs/1910.09529

(Malitsky, Y. and Mishchenko, K., Adaptive Gradient Descent without Descent, arXiv:1910.09529v2, 2020.)

![AGD-without-Descent](AGD-without-Descent.png)

解説:

適切な仮定の下、勾配の大域的な Lipschitz 定数が未知でも収束する適応的勾配降下法を提案した論文。
局所的な曲率を推定し、ステップサイズを自動的に調整し、各反復で目的関数値が単調減少するとは限らないことが特徴。
実際、上記アルゴリズムの4行目右側に注目すると、L-smoothの定義式に基づく、直接的な推定になっているのが読み取れる。

証明の中心は Lyapunov 型のエネルギー不等式であり、目的関数値の単調減少に依存せずに収束性を保証する。
