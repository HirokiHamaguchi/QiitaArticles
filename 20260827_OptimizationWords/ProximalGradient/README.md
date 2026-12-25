# Proximal Gradient

文献:

https://en.wikipedia.org/wiki/Proximal_gradient_methods_for_learning

https://doi.org/10.1137/1.9781611974997

(Beck, A., First-Order Methods in Optimization, SIAM, 2017. Chapter 10: The Proximal Gradient Method)
<br>

https://qiita.com/hari64/items/f05fea3f9142826c1031

(私の記事)

解説:

日本語では近接勾配。微分可能な凸関数 $f$ と、非滑らかでもよい閉凸関数 $g$ の和を最小化するとき、適切なステップサイズ $\lambda>0$ に対して

$$
x_{k+1}=\operatorname{prox}_{\lambda g}\bigl(x_k-\lambda\nabla f(x_k)\bigr)
$$

と更新する。詳しくは[私の記事](https://qiita.com/hari64/items/f05fea3f9142826c1031)などを見て下さい。
