# Cyclical Monotonicity

文献:

https://en.wikipedia.org/wiki/Cyclical_monotonicity

解説:

ある関数 $f\colon U\subseteq\mathbb R^n \to \mathbb R^n$ が巡回単調であるとは、任意の $x_1,\ldots,x_m\in U$ ($x_{m+1}=x_1$) に対し、

$$
\sum_{i=1}^m\langle f(x_i),x_i-x_{i+1}\rangle\ge0
$$

が成立すること。$m=2$ は通常の単調性に一致する。

1次元では通常の意味のmonotonicity、つまり、単調非減少性と同値である。$\Rightarrow$ は $m=2$ より直ちに従う。 $\Leftarrow$ は、$f$ が単調非減少なら、$x_i$ と $f(x_i)$ は同順に並び、並べ替え不等式より、
$$
\sum_i f(x_i)x_i\ge\sum_i f(x_i)x_{i+1},
$$
となるため、$f$ は巡回単調である。

また、凸関数の勾配は巡回単調である。微分可能な凸関数 $F$ について、
$$
F(x_{i+1})\ge F(x_i)+\langle\nabla F(x_i),x_{i+1}-x_i\rangle
$$
であり、$i$ について総和を取ると、左辺と右辺の関数値が相殺され、
$$
\sum_i\langle\nabla F(x_i),x_i-x_{i+1}\rangle\ge0.
$$
となる為である。

この逆が、Rockafellar の定理であり、本記事の別場所にて述べる。
