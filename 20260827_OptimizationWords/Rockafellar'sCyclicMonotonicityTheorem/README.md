# Rockafellar's Cyclic Monotonicity Theorem

文献:

https://arxiv.org/abs/2610.20542

(De Pascale, L. and Pegon, P., The Quasi-Convex Rockafellar Theorem, arXiv:2610.20542, 2026.)

解説:

Rockafellarの名を冠する定理は複数あるため、ここでは内容が分かるように「Rockafellar's Cyclic Monotonicity Theorem」と表記する。

簡単な結果に絞って記す。cyclic monotone (巡回単調) な $f\colon \mathbb{R}^n \to \mathbb{R}$ に対し、凸関数 $F$ が存在して $f(x)\in\partial F(x)$ となる。さらに $f$ が連続なら、$f=\nabla F$。

概略としては、$x_0\in\mathbb R^n$ を固定して、
$$
F(x)=\sup_{\substack{m\ge0\\x_1,\ldots,x_m\in\mathbb R^n}}
\left\{
\sum_{i=0}^{m-1}\langle f(x_i),x_{i+1}-x_i\rangle
+\langle f(x_m),x-x_m\rangle
\right\}
$$
とすると、実際に主張が証明できる。
