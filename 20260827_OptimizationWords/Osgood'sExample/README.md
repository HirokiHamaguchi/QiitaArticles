# Osgood's Example

文献:

https://www.jstor.org/stable/1988823?seq=1

(Osgood, W. F. (1916). On functions of several complex variables. *Transactions of the American Mathematical Society*, **17**(1), 1–8.)

https://en.wikipedia.org/wiki/Subanalytic_set

解説:

前提として、いくつかの集合の分類を整理する。詳しくはWikiなどを参照。

| | 等式のみ | 等式・不等式の有限ブール結合 | 相対コンパクトな半解析集合の射影 |
| --- | --- | --- | --- |
| **多項式（大域的）** | algebraic（代数的） | semialgebraic（半代数的） | --- |
| **実解析関数（局所的）** | analytic（実解析） | semianalytic（半解析） | subanalytic（部分解析） |

ここで、現代的に再構築されたOsgood's Exampleの主張は、$u,v\in\mathbb R$ に対して、集合
$$
S \coloneqq \{(u,uv,uve^v)\in\mathbb R^3 \;\mid\; |u|\leq1,\ |v|\leq1\}
$$
は subanalytic であるが、原点において semianalytic ではないというもの。

その基となる、1916年の結果を示そう。以下、$f\equiv0$ は、考えている定義域上で関数 $f$ が恒等的に0であることを表す。
示すのは、$\mathbb{R}^3$ の原点近傍で実解析的な関数 $F(x,y,z)$ が原点近傍で $F(u,uv,uve^v)\equiv0$ を満たすならば、原点近傍で $F\equiv0$ であること。
ここでは略証のみ示す。

まず、実解析性の定義により、ある斉次多項式 $F_n \colon \mathbb{R}^3 \to \mathbb{R}$ ($n=0,1,2,\ldots$) が存在して、

$$
\begin{align*}
F(x,y,z) &\coloneqq \sum_{i,j,k\geq0}a_{ijk}x^iy^jz^k = \sum_{n=0}^{\infty}\sum_{i+j+k=n}a_{ijk}x^iy^jz^k\\
&= \sum_{n=0}^{\infty}F_n(x,y,z)
\end{align*}
$$

と展開出来る。斉次性より、原点の十分小さい近傍において、

$$
0 \equiv F(u,uv,uve^v) =\sum_{n=0}^{\infty}u^nF_n(1,v,ve^v)
$$

が近傍内の任意の $u \in \mathbb{R}$ で成立するので、各 $F_n$ について、高々 $\ell$ 次の多項式 $P_\ell$ を用いて、

$$
\begin{align*}
0 &\equiv F_n(1,v,ve^v) = \sum_{i=0}^{n}\sum_{j+k=n-i} a_{ijk} v^{j+k} e^{kv}\\
   &= \sum_{\ell=0}^{n}v^\ell P_\ell(e^v).
\end{align*}
$$

と更に展開出来、かつこれが近傍内の任意の $v \in \mathbb{R}$ で成立する。
右辺は複素変数 $v$ に関する整関数でもあるため、[一致の定理](https://ja.wikipedia.org/wiki/一致の定理)より、すべての $v\in\mathbb C$ についても成立する。

近傍内の任意の $v_0\in\mathbb C$ を固定し、$v_\ell\coloneqq v_0+\ell \cdot 2\pi \mathrm{i}$ ($\ell=0,\ldots,n$) に対してこの式を並べると、$e^{v_\ell}=e^{v_0} \cdot e^{\ell \cdot 2\pi \mathrm{i}}=e^{v_0}$ なので、

$$
\begin{pmatrix}
1 & v_0 & v_0^2 & \cdots & v_0^n \\
1 & v_1 & v_1^2 & \cdots & v_1^n \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
1 & v_n & v_n^2 & \cdots & v_n^n
\end{pmatrix}
\begin{pmatrix}
P_0(e^{v_0}) \\
P_1(e^{v_0}) \\
\vdots \\
P_n(e^{v_0})
\end{pmatrix}
=\begin{pmatrix}
0 \\
0 \\ \vdots \\ 0
\end{pmatrix}
$$

と書けて、係数行列 は各 $v_0, \dots, v_n$ が相異なる Vandermonde 行列なので正則。よって、$P_0(e^{v_0})=\cdots=P_n(e^{v_0})=0$ を得る。

$v_0$ は任意であるから、各 $P_j$ は無限個の零点を持ち、恒等的に0である。したがって、すべての $n$ について $F_n\equiv0$ となり、$F\equiv0$ を得る。 $\square$
