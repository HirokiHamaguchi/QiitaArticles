# Landau--Kolmogorov Inequality

文献:

https://en.wikipedia.org/wiki/Landau%E2%80%93Kolmogorov_inequality

https://mathworld.wolfram.com/Landau-KolmogorovConstants.html

https://onlinelibrary.wiley.com/doi/10.1002/mana.202300567

(Rainer, A. and Schindl, G., Interpolation of derivatives and ultradifferentiable regularity, Mathematische Nachrichten, 298(2):617–635, 2025.)

![Interpolation-of-derivatives-and-ultradifferentiable-regularity](Interpolation-of-derivatives-and-ultradifferentiable-regularity.png)

解説:

ランダウ–コルモゴロフと読む。
関数 $f \colon \mathbb{R}^n\to\mathbb{R}$ が $L_1$-smoothかつ $L_r$-smoothである、すなわち、$\nabla f$ が $L_1$-Lipschitz連続かつ $\nabla^r f$ が $L_r$-Lipschitz連続であるという設定を考える。
中間の $L_j$-smoothness ($j=2,\ldots,r-1$) を保証するのが、この不等式。

もし $f$ が $C^{r+1}$ 級であれば、$L_r$ を $f^{(r+1)}$ の上界で置き換えられるので簡単。

一方で、$f$ が $C^r$ 級だけだと、この議論を直接回避するためには、[少し強い結果](https://iopscience.iop.org/article/10.1070/SM1997v188n12ABEH000274) (DOI 10.1070/SM1997v188n12ABEH000274)が必要。

ただ、$f$ が $C^r$ 級で、かつ通常のLandau--Kolmogorov不等式だけを使う場合にも、以下のように導ける。
恐らくこの議論は極めて微小な新規性を持つ?

For every $x,y\in\mathbb R^n$ ($x\neq y$) and $v\in\mathbb S^{n-1}$, define $g_{x,y,v}\colon\mathbb R\to\mathbb R$ by

$$
g_{x,y,v}(t) \coloneqq \frac{\bigl(Df(x+tv)-Df(y+tv)\bigr)[v]}{\|x-y\|_2}.
$$

Since $f\in C^r(\mathbb R^n)$, we have $g_{x,y,v}\in C^{r-1}(\mathbb R)$ and

$$
g_{x,y,v}^{(k-1)}(t) = \frac{\bigl(D^kf(x+tv)-D^kf(y+tv)\bigr)[v,\ldots,v]}{\|x-y\|_2}
$$

for all $k=1,\ldots,r$.
In the following, we use the Banach's theorem (See https://arxiv.org/html/1810.09373v1#S1, for example.)
Then, we have

$$
\begin{aligned}
L_k
&\coloneqq \sup_{x\neq y} \frac{\|D^kf(x)-D^kf(y)\|_{\mathrm{op}}}{\|x-y\|_2} && \text{(Definition)} \\
&= \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \frac{\left|\bigl(D^kf(x)-D^kf(y)\bigr)[v,\ldots,v]\right|}{\|x-y\|_2} && \text{(Banach's theorem)} \\
&= \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \sup_{t\in\mathbb R} \frac{\left|\bigl(D^kf(x+tv)-D^kf(y+tv)\bigr)[v,\ldots,v]\right|}{\|x-y\|_2} && \text{(Translation invariance)} \\
&= \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \|g_{x,y,v}^{(k-1)}\|_{L^\infty(\mathbb R)}. && \text{(Notation)}
\end{aligned}
$$

In particular, since $L_1,L_r<\infty$, the Landau–Kolmogorov inequality is applicable to $g_{x,y,v}$. Thus, for every $j=2,\ldots,r-1$, we obtain

$$
\begin{aligned}
L_j
&= \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \|g_{x,y,v}^{(j-1)}\|_{L^\infty(\mathbb R)} && \text{(By the above identity)} \\
&\leq \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \left( K_{r-1,j-1} \|g_{x,y,v}\|_{L^\infty(\mathbb R)}^{\frac{r-j}{r-1}} \|g_{x,y,v}^{(r-1)}\|_{L^\infty(\mathbb R)}^{\frac{j-1}{r-1}} \right) && \text{(Landau–Kolmogorov inequality)} \\
&\leq K_{r-1,j-1} \left( \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \|g_{x,y,v}\|_{L^\infty(\mathbb R)} \right)^{\frac{r-j}{r-1}} \left( \sup_{x\neq y} \sup_{v\in\mathbb S^{n-1}} \|g_{x,y,v}^{(r-1)}\|_{L^\infty(\mathbb R)} \right)^{\frac{j-1}{r-1}} && \text{(sup is submultiplicative)} \\
&= K_{r-1,j-1} L_1^{\frac{r-j}{r-1}} L_r^{\frac{j-1}{r-1}} && \text{(By the above identity)} \\
&\leq 2 L_1^{\frac{r-j}{r-1}} L_r^{\frac{j-1}{r-1}}. && (K_{r-1,j-1}\leq 2)
\end{aligned}
$$
