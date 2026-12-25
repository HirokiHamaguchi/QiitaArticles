# Generalized Jacobian

文献:

https://en.wikipedia.org/wiki/Clarke's_generalized_Jacobian

https://epubs.siam.org/doi/10.1137/1.9781611971309.ch2

(Clarke, F. H., Optimization and Nonsmooth Analysis, SIAM, 1990.)

![Optimization and Nonsmooth Analysis](Optimization-and-Nonsmooth-Analysis.png)

解説:

[Generalized Gradient](../README.md#generalized-gradient)のベクトル値関数版。

局所Lipschitz連続な $F\colon\mathbb R^n\to\mathbb R^m$ の微分可能な点 (なお、[Rademacherの定理](../README.md#rademachers-theorem)より殆ど至る点で微分可能) 全体を $D_F$ として(なお、上記画像では、$\Omega_F$ が微分不可能な点集合を表している)、

$$
\begin{align*}
    \partial_B F(x) &\coloneqq \left\{V\in\mathbb R^{m\times n}\mid \exists (x_k)_{k\geq 1}\subset D_F,\ x_k\to x,\ JF(x_k)\to V\right\},\\
    \partial_C F(x) &\coloneqq \operatorname{conv}\partial_B F(x)
\end{align*}
$$

と定めたとき、前者をB-subdifferential、後者をClarke generalized Jacobianという。

特に $\nabla f$ が局所Lipschitz連続なとき、$F=\nabla f$ としたものが $f$ のClarke generalized Hessian。
