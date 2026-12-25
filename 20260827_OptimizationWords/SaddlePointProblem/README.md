# Saddle-Point Problem

文献:

https://en.wikipedia.org/wiki/Saddle_point

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf

(Boyd, S. and Vandenberghe, L., Convex Optimization, Cambridge University Press, 2004.)

![Convex-Optimization](Convex-Optimization.png)

解説:

日本語では鞍点問題で、ここではmin-max問題における鞍点を扱う。鞍点とは要するに以下のような点のこと。

![Saddle-Point](Saddle-Point.png)

上記教科書の定義を満たす鞍点が存在するとき、

$$
\sup_{z\in Z}\inf_{w\in W}f(w,z)=\inf_{w\in W}\sup_{z\in Z}f(w,z)
$$

が成立しており、いかにもmin-max問題っぽい雰囲気を感じられる。
そして、zero-sum gameのような設定を考えると、互いに相手の戦略に対して最適戦略を選択した結果が鞍点になり、Nash均衡などとの結びつきも理解できる。
