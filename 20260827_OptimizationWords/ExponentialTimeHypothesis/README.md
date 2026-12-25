# Exponential Time Hypothesis

文献:

https://en.wikipedia.org/wiki/Exponential_time_hypothesis

https://doi.org/10.1006/jcss.2000.1727

(Impagliazzo, R. and Paturi, R., On the Complexity of k-SAT, Journal of Computer and System Sciences, 2001.)

解説:

指数時間仮説、ETHとも。
$n$ 変数の3-SATについて、ある定数 $c>0$ が存在し、$O(2^{cn})$ 時間のアルゴリズムが存在しないという仮説。
したがって、ETHの下では $2^{o(n)}$ 時間の3-SATアルゴリズムも存在しない。
もしこれが正しければ、$P\ne NP$ が示される。

関連するStrong Exponential Time Hypothesis (SETH) は、任意の $\varepsilon>0$ に対し、ある節幅 $k$ の $k$-SATが $O((2-\varepsilon)^n)$ 時間では解けない、というより強い仮説。

2026年現在、反証が主張されており、3-SATを決定論的な $2^{o(n)}$ 時間で解くアルゴリズムを与えられるとされている。
正しければSETHも偽になるが、$\mathrm P=\mathrm{NP}$ の解決ではないので注意。
