# Semismoothness

文献:

https://doi.org/10.1007/BF01581275

("A nonsmooth version of Newton's method")
<br>

https://www.polyu.edu.hk/ama/profile/dfsun/files/A%20QUADRATICALLY%20CONVERGENT%20NEWTON%20METHOD%20FOR_published.pdf

解説:

局所Lipschitz連続な $F\colon\mathbb R^n\to\mathbb R^m$ が $x$ でsemismoothであるとは、そこで任意の方向に方向微分可能であり、

$$
F(x+h)-F(x)-Vh=o(\|h\|)\quad(h\to 0)
$$

が任意の $V\in\partial_C F(x+h)$ に対して成立すること。
(ただし、$\partial_C F(x)$ は[generalized Jacobian](../README.md#generalized-jacobian)を表す。)
右辺を $\mathcal{O}(\|h\|^2)$ にできるとき、strongly semismoothという。

Newton法において、解で $F$ がsemismoothなら局所超一次収束、strongly semismoothなら局所二次収束する。

![Semismooth Newton](Semismooth-Newton.png)

(上図は $f(x)=a(x)(|x|-\log(1+|x|))$ の最小化にNewton法を適用したもの。ただし、$a(x)$ は $x<0$ なら $3/2$、それ以外では $1$ とした。)

諸々todo.
