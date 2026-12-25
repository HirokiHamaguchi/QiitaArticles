# Luo--Tseng Error Bound

文献:

https://link.springer.com/article/10.1007/BF02096261

(Luo, Z.-Q. and Tseng, P., Error Bounds and Convergence Analysis of Feasible Descent Methods: A General Approach, Annals of Operations Research, 1993. 提案論文。)
<br>

https://arxiv.org/abs/1602.02915

(Li, G. and Pong, T. K., Calculus of the Exponent of Kurdyka-Łojasiewicz Inequality and Its Applications to Linear Convergence of First-Order Methods, arXiv:1602.02915, 2016.)

![Calculus-of-the-exponent-of-Kurdyka-Łojasiewicz-inequality-and-its-applications-to-linear-convergence-of-first-order-methods](Calculus-of-the-exponent-of-Kurdyka-Łojasiewicz-inequality-and-its-applications-to-linear-convergence-of-first-order-methods.png)

解説:

First-order error boundとも。

Error boundは、一般に $\mathrm{dist}(x, \mathcal{X}) \leq c r(x)$ などの形で記述される。
Luo--Tseng Error Boundでは、$\mathcal{X}$ を停留点集合とし、$r(x)$ として近接勾配法を1回適用したときの移動距離を用いている。
つまり、近接勾配法で殆ど動かなくなったとき、実際に停留点の近くにいることを保証している。
