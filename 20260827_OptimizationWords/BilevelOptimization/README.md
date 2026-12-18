# Bilevel Optimization

文献:

https://en.wikipedia.org/wiki/Bilevel_optimization

https://link.springer.com/book/10.1007/978-1-4757-2836-1

(Bard, J. F., Practical Bilevel Optimization: Algorithms and Applications, Springer, 1998.)

![Practical-Bilevel-Optimization-Algorithms-and-Applications](Practical-Bilevel-Optimization-Algorithms-and-Applications.png)

https://qiita.com/wilier/items/02c1d555fb8f0cb49840

(生物学関連の応用例。「細胞成長を目的関数としたときの最適なフラックス分布」を求めているよう。)

解説:

日本語では[2段階最適化](https://aip.riken.jp/uploads/fecafa5af37d3bb3c72bb9f4c133bc89.pdf)や[2段階計画](https://www.ism.ac.jp/~mirai/opta/seminar01.html)、[2レベル計画](https://orsj.org/wp-content/or-archives50/pdf/a_s/1998_156.pdf)と呼ばれているようである。

上記画像のように、上位問題が $x$ を選び、その $x$ に対する下位問題の最適解が $y$ でなければならない。 argminで書かれることもある。

例えばハイパーパラメータ選択では、下位で訓練データに対する損失を最小化するモデルパラメータを選択し、上位で検証データに対する損失を最小化するハイパーパラメータを選択する、などの用例がある。

(一見すると検証データで最適化するなんてダメでは? と思うが、通常のグリッドサーチの代替と考えたり、上位でも正則化を入れたり適切に設計したりして過学習を防げば、自然であろう。)
