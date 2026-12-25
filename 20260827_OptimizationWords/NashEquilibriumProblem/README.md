# Nash Equilibrium Problem

文献:

https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1

![Wiki](Wiki.png)

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=237

(Boyd, S. and Vandenberghe, L., Convex Optimization, Cambridge University Press, 2004. Section 5.2.5: Mixed strategies for matrix gamesあたりなどがやや関連している)
<br>

https://palomar.home.ece.ust.hk/papers/2010/ScutariPalomaFacchineiPang_SPMag2010_VI.pdf

(Scutari, G., Palomar, D. P., Facchinei, F. and Pang, J.-S., Convex Optimization, Game Theory, and Variational Inequality Theory, IEEE Signal Processing Magazine, 27(3):35–49, 2010.)

![Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-1](Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-1.png)

![Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-2](Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-2.png)

解説:

ゲーム理論でなじみ深いナッシュ均衡。
意外に最適化と関わりがあり、変分不等式や鞍点問題などと密接に関係する。
上記の定式化では、各プレイヤーが他のプレイヤーの戦略を固定して、自分の目的関数を最小化する。
その最適性条件を全プレイヤーについて同時に満たす点が均衡となる。
適切な条件下で、その最適性条件をまとめて変分不等式として表せる。
