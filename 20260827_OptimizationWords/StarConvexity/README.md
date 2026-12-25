# Star Convexity

文献:

https://link.springer.com/article/10.1007/s10107-006-0706-8

(Nesterov, Y. and Polyak, B. T., Cubic Regularization of Newton Method and Its Global Performance, Mathematical Programming, 2006. 星型凸性の提案論文、Section 4.1 の Definition 1。)
<br>

https://en.wikipedia.org/wiki/Star_domain

(領域としての星型凸性。ここで扱うのは関数としての星型凸性だが、密接な関係がある。)

![Wiki](Wiki.png)

解説:

大域最適解の集合 $X^\star$ が非空で、任意の $x^\star \in X^\star$ と任意の $x \in X$ について、それらを結んだ線分上で凸性が成立する、つまり、

$$
f(\alpha x^\star + (1 - \alpha) x) \leq \alpha f(x^\star) + (1 - \alpha) f(x), \quad \forall \alpha \in [0, 1]
$$

となる。

関数としての星型凸性は、任意の大域最小点 $x^\star$ について、そのepigraphが $(x^\star,f(x^\star))$ を中心として星型になることと同値。epigraphがどこかの点を中心として星型になる、という条件だけでは不十分である。

ただし、劣位集合についての星型凸性とは同値ではないので、注意が必要。$\sqrt{\lvert x \rvert}$ などが具体例。
