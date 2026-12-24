# Rademacher Complexity

文献:

https://en.wikipedia.org/wiki/Rademacher_complexity

https://en.wikipedia.org/wiki/Rademacher_distribution

解説:

$\Pr(\sigma=1)=\Pr(\sigma=-1)=\frac{1}{2}$ を満たす確率変数 $\sigma$ をラデマッハ確率変数という。

二値関数族 $\mathcal{H}\subseteq\{-1,+1\}^{\mathcal{X}}$ の[VC次元](../README.md#vc-dimension)を $d<\infty$ とすると、標本サイズ $n$ に対するRademacher複雑度は次を満たす。

$$
\mathfrak{R}_n(\mathcal{H})=\mathcal{O}\left(\sqrt{\frac{d}{n}}\right)
$$

諸々todo.
