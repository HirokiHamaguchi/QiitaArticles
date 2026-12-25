# Variational Inequality

文献:

https://en.wikipedia.org/wiki/Variational_inequality

https://www.kurims.kyoto-u.ac.jp/coss/coss2019/hayashi-lecture1.pdf

(林俊介「変分不等式問題と相補性問題の(基礎)理論とその周辺」、組合せ最適化セミナー、2019年)
<br>

https://doi.org/10.1007/b97543

(Facchinei, F. and Pang, J.-S., Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I, Springer, 2003.)

![単位球上の変分不等式とnatural mapの例](Variational-Inequality-Natural-Map.png)

(この画像は、上記の本を輪読した時に作成した図)

解説:

日本語では変分不等式。集合 $K\subseteq\mathbb R^n$ と写像 $F \colon K\to\mathbb R^n$ に対して、

$$
x^\star\in K,\qquad
\langle F(x^\star),x-x^\star\rangle\ge0
\quad\text{for all }x\in K
$$

を満たす点を探す問題。

$-F$ を力のベクトル場とみなすと、集合の制約の下での釣り合いとして解釈できる。
$K$ が非空の閉凸集合なら、射影 $\Pi_K$ を使ったnatural map $F_K^{\mathrm{nat}}(x)=x-\Pi_K(x-F(x))$ の零点を探す問題として表せる(上図参照)。

$K$ が凸集合で、$f$ が微分可能な凸関数なら、$F=\nabla f$ とした条件は $K$ 上での $f$ の最小化の最適性条件になる。
ただし、一般の $F$ が何らかの関数の勾配とは限らないので、変分不等式は最適化より広い問題を扱える。

最適化の教科書の著者としても目にする、福島雅夫先生や山下信雄先生などがこの分野では有名。
