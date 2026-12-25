# Generalized Gradient

文献:

https://epubs.siam.org/doi/10.1137/1.9781611971309.ch2

(Clarke, F. H., Optimization and Nonsmooth Analysis, SIAM, 1990.)

![Optimization-and-Nonsmooth-Analysis-1](Optimization-and-Nonsmooth-Analysis-1.png)

![Optimization-and-Nonsmooth-Analysis-2](Optimization-and-Nonsmooth-Analysis-2.png)

解説:

[Clarke subdifferential](https://link.springer.com/article/10.1007/s10208-020-09489-2)とも。

局所Lipschitz連続な $f\colon\mathbb R^n\to\mathbb R$ に対し、一般化方向微分を用いて、

$$
\partial_C f(x)\coloneqq\left\{v\in\mathbb R^n\mid \langle v,d\rangle\leq f^\circ(x;d)\quad\forall d\in\mathbb R^n\right\}
$$

と定義される。

例えば、$|x|$ では $\partial_C f(0)=[-1,1]$ であり、凸関数の場合は一般化方向微分と通常の方向微分が一致する為、[通常の劣微分に一致する](https://web.stanford.edu/class/ee364b/lectures/subgradients_slides.pdf#page=33)。
