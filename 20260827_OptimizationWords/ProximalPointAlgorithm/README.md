# Proximal Point Algorithm

文献:

https://stanford.edu/~boyd/papers/pdf/prox_algs.pdf

(Parikh, N. and Boyd, S., Proximal Algorithms, Foundations and Trends in Optimization, 2014.)
<br>

https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ProximalGradientMethod.html

解説:

近接点法。凸関数 $f$ の近接作用素が計算できるとき、以下の反復で $f$ の最小化を行う:

$$
x_{k+1}=\mathop{\mathrm{prox}}_{\lambda_k f}(x_k) =\mathop{\mathrm{argmin}}_x
\left\{f(x)+\frac{1}{2\lambda_k}\|x-x_k\|^2\right\}, \qquad \lambda_k>0.
$$

$f$ が微分可能な場合、$x_{k+1} = x_k-\lambda_k\nabla f(x_{k+1})$ という陰的な更新になる。

Proximal Gradient Descentは、$f+g$ に対して、

$$
x_{k+1}=\mathop{\mathrm{prox}}_{\lambda_k g}(x_k-\lambda_k\nabla f(x_k)), \qquad \lambda_k>0.
$$

としていたので、それと比べると分かりやすい。近接勾配法で滑らかな項を0にした場合にあたる。
