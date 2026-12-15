# Fine-Grained Complexity <!-- LLDisable -->

文献:

https://en.wikipedia.org/wiki/Fine_grained_complexity

https://doi.org/10.1109/FOCS.2010.67

(Vassilevska Williams, V. and Williams, R., Subcubic Equivalences Between Path, Matrix and Triangle Problems, FOCS, 2010。最短路・行列・三角形問題の間で、真に劣三乗時間への改善が連動することを示した基礎論文)

解説:

日本語では詳細計算量などと呼ばれる。
多項式時間で解けるかどうかより細かく、例えば $\mathcal{O}(n^2)$ 時間かかる問題が $\mathcal{O}(n^{2-\varepsilon})$ 時間に改善できるのか、などを議論する。

NP困難性が主に「多項式時間で解けるか」を区別するのに対し、こちらは既に多項式時間アルゴリズムがある問題にも有用。

Wikipediaでは、

* Strong Exponential Time Hypothesis (SETH)
* the Orthogonal Vectors hypothesis (OV)
* the 3-SUM hypothesis
* the All-Pairs Shortest Paths (APSP) hypothesis

のいずれかに基づいて議論されることが多いと書かれている。
ただし、2026年現在、OV仮説以外は反証したとする報告がある。

大まかには、以下のような仮説である。$\varepsilon>0$ を任意の定数とする。

* SETH: $k \geq 3$ について、$n$ 変数の $k$-SAT を $\mathcal{O}((2-\varepsilon)^n)$ 時間で解くアルゴリズムは存在しない。
* OV: $n$ 個の $d=\omega(\log n)$ 次元ブールベクトルから直交するペアを検出する問題は、$\mathcal{O}(n^{2-\varepsilon})$ 時間では解けない。
* 3SUM: $n$ 個の整数から和がゼロとなる3要素を検出する問題は、$\mathcal{O}(n^{2-\varepsilon})$ 時間では解けない。
* APSP: $n$ 頂点の重み付きグラフにおける全点対最短経路問題は、$\mathcal{O}(n^{3-\varepsilon})$ 時間では解けない。
