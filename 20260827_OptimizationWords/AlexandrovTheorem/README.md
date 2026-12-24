# Alexandrov Theorem

文献:

https://en.wikipedia.org/wiki/Alexandrov_theorem

![Wiki](Wiki.png)

https://people.math.sc.edu/howard/Notes/alex.pdf

(p.19に主張、p.20から証明)

解説:

関数 $f$ が凸であるとき、殆ど至る点で2階微分が存在する。

なお、[Rademacher's Theorem](../README.md#rademachers-theorem)に密接に関係する。

[上記文献](https://people.math.sc.edu/howard/Notes/alex.pdf)に基づく略証だけ記す。$\nabla f(x)$ を $\partial f(x)$ に置き換えたうえで、まず、

$$
F(x) \coloneqq x+\partial f(x),\qquad
G(y) \coloneqq \{x\in\mathbb{R}^n\mid y\in F(x)\}
$$

とおく。この逆写像 $G$ は一価 (つまり、$G(y)$ が単集合) かつ1-Lipschitz連続である。Rademacherの定理より $G$ は殆ど至る所で微分可能であり、Sard Type Theoremと呼ばれる結果などを用いると

$$
(\partial f)'(x)=F'(x)-I=G'(y)^{-1}-I
$$

を得る。
