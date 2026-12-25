# Clarke Regularity

文献:

https://sites.math.washington.edu/~rtr/papers/rtr169-VarAnalysis-RockWets.pdf

(Rockafellar, R. T. and Wets, R. J.-B., Variational Analysis, Springer, 1998. Definition 6.4が集合におけるClarke regularityの定義)
<br>

https://epubs.siam.org/doi/book/10.1137/1.9781611971309

(Clarke, F. H., Optimization and Nonsmooth Analysis, SIAM, 1990. Definition 2.3.4が関数におけるClarke regularityの定義)
<br>

https://doi.org/10.1007/s10208-020-09489-2

(Riis, E. S., Ehrhardt, M. J., Quispel, G. R. W. and Schönlieb, C.-B., A Geometric Integration Approach to Nonsmooth, Nonconvex Optimisation, Foundations of Computational Mathematics, 22, 2022. 同様に関数版の方の出典)

解説:

Clarke regularityは、集合と関数の両方について使われる。

先に集合の場合について。

$C\subset\mathbb R^n$ と $\bar{x}\in C$ を取る。

$C$ が $\bar{x}$ でClarke regularであるとは、$C$ がそこで局所閉であり、かつ $\widehat N_C(\bar{x})=N_C(\bar{x})$ となることである(variational analysis 定義6.4)。

なお、regular normal cone $\widehat{N_C}(\bar{x})$ と normal cone $N_C(\bar{x})$ は、それぞれ次のように定義される(variational analysis 定義6.3):

$$
\begin{align*}
    \widehat{N_C}(\bar{x}) & \coloneqq \left\{ v\in\mathbb R^n \  \middle| \  \langle v,x-\bar{x} \rangle \le o(\| x - \bar{x}\|) \  \forall x \in C \right\}, \\
    N_C(\bar{x})           & \coloneqq \left\{ v\in\mathbb R^n \  \middle| \  \exists (x_k)_{k\ge1} \subset C,\  \exists v_k\in\widehat N_C(x_k),\  x_k\to\bar{x},\  v_k\to v \right\}.
\end{align*}
$$

ただし、$o$ はlittle-o記法。

以下の図をじっくり見比べると分かりやすい。

| Clarke regular | Clarke irregular |
| --- | --- |
| ![Clarke regular](variational_analysis_Fig6-5.png) | ![Clarke irregular](variational_analysis_Fig6-6.png) |

続いて、関数の場合について。

$f\colon \mathbb R^n\to\mathbb R$ と $\bar{x} \in \mathbb R^n$ を取り、そのある近傍でLipschitz連続であるとする。

$f$ が $\bar{x}$ でClarke regularであるとは、すべての方向 $d\in\mathbb R^n$ で通常の方向微分が存在し、かつ $f'(\bar{x};d)=f^\circ(\bar{x};d)$ となることである(Optimization and nonsmooth analysis 定義2.3.4)。

なお、通常の片側方向微分 $f'(\bar{x};d)$ と Clarke一般化方向微分 $f^\circ(\bar{x};d)$ は、それぞれ次のように定義される(Riisらの定義2.2, 2.10、[細矢祐誉氏によるスライド](https://cf517910.cloudfree.jp/sagarab.pdf)):

$$
\begin{align*}
f'(\bar{x};d) & \coloneqq \lim_{t\downarrow0}\frac{f(\bar{x}+td)-f(\bar{x})}t, \\
f^\circ(\bar{x};d) & \coloneqq \limsup_{\substack{y\to\bar{x}\\t\downarrow0}} \frac{f(y+td)-f(y)}t.
\end{align*}
$$

見てわかる通り、基点を動かしても成立するか? という条件を足したのがClarke regularの要点であり、自然な対応が見て取れる。
