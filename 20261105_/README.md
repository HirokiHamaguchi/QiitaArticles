# 接錐・法錐から理解する変分不等式と相補性

制約付き最適化の一次条件は、法錐を使うと

$$
0\in\nabla f(\bar x)+N_C(\bar x)
$$

と書けます。勾配を一般の写像 $F$ に置き換えた
$0\in F(\bar x)+N_C(\bar x)$ は、どのような条件なのでしょうか。
また、なぜ凸集合では変分不等式になり、非負直交錐では相補性になるのでしょうか。

本記事は、このつながりを *Variational Analysis*[^RW] 第6章、
特に例6.13に沿って説明します。まず4種類の錐を定義し、
それらが一致しない例と一致条件を整理します。
その後、一次最適性条件、変分不等式、相補性、射影による固定点表示を導きます。
定理・式番号とページ番号は原著のものです。

以下では $C\subseteq\mathbb R^n$ を非空閉集合、$\bar x\in C$ とします。
内積とノルムはEuclid空間のものです。
$x^k\to_C\bar x$ は、$x^k\in C$ かつ $x^k\to\bar x$ を表します。
閉性を仮定する結果の多くは、$\bar x$ の近傍で閉という局所閉性でも成立します。

## 4種類の接錐・法錐

### 接錐 $T_C(\bar x)$

**接錐**は、実行可能な点列によって実現できる一次方向を集めた集合です
(定義6.1、p.197)。

$$
T_C(\bar x)
=\left\{w:\exists\,t_k\downarrow0,\ w^k\to w,
\ \bar x+t_kw^k\in C\right\}.
$$

すなわち、$\bar x+t_kw+o(t_k)$ という形の実行可能点があれば十分です。
直線 $\bar x+tw$ 自体が実行可能である必要はありません。
接錐は閉錐ですが、一般には凸ではありません (命題6.2)。

### 正則接錐 $\widehat T_C(\bar x)$

**正則接錐**は、任意の始点列 $\bar x^k\to_C\bar x$ と
任意の $t_k\downarrow0$ に対して、$w^k\to w$ を選んで

$$
\bar x^k+t_kw^k\in C
$$

とできる方向 $w$ の集合です (定義6.25、p.217)。
Clarke tangent coneとも呼ばれます。

接錐では始点が $\bar x$ に固定され、都合のよいスケールの列を選べます。
正則接錐では、始点とスケールをどのように変化させても対応する必要があります。
したがって、

$$
\widehat T_C(\bar x)\subseteq T_C(\bar x).
$$

正則接錐は常に閉凸錐です (定理6.26)。

### 正則法錐 $\widehat N_C(\bar x)$

**正則法錐**は、実行可能変位との内積が一次の精度で非正になるベクトルの集合です
(定義6.3、pp.199–200)。

$$
\widehat N_C(\bar x)
=\left\{v:\langle v,x-\bar x\rangle
\leq o(\|x-\bar x\|)\quad(x\to_C\bar x)\right\}.
$$

ここでの条件は、ある剰余 $r(x)$ が存在して
$r(x)/\|x-\bar x\|\to0$ かつ
$\langle v,x-\bar x\rangle\leq r(x)$ となる、という意味です。
孤立点では条件は自動的に成立し、正則法錐は $\mathbb R^n$ になります。
正則法錐は、後述のとおり接錐の極錐であり、常に閉凸錐です (命題6.5)。

### 法錐 $N_C(\bar x)$

**法錐**は、近傍の正則法線の極限を集めた集合です
(定義6.3、p.199)。limiting normal coneとも呼ばれます。

$$
N_C(\bar x)
=\left\{v:\exists\,x^k\to_C\bar x,\ v^k\to v,
\ v^k\in\widehat N_C(x^k)\right\}.
$$

定数列 $x^k=\bar x$ も許されるため、

$$
\widehat N_C(\bar x)\subseteq N_C(\bar x).
$$

法錐は閉錐ですが、一般には凸ではありません (命題6.5)。
また、$x^k\to_C\bar x$、$v^k\in N_C(x^k)$、$v^k\to v$ なら
$v\in N_C(\bar x)$ となります (命題6.6)。
近傍の点で得た条件を極限へ移す際には、この性質が役立ちます。

### 一致しない例: 非凸な角

原点で次の集合を考えます。

$$
C=\{x:x_1\geq0\}\cup\{x:x_2\geq0\}.
$$

原著のFig. 6-6、Fig. 6-15と同じく、内側に入り込んだ角を持つ例です。

![非凸な角における4種類の錐](figs/irregular_corner.png)

$C$ は閉錐なので、$T_C(0)=C$ です。
実際、$w\in C$ なら $t_kw\in C$ です。
逆に $t_kw^k\in C$ なら、錐であることから $w^k\in C$ であり、
閉性によって極限 $w$ も $C$ に入ります。

正則接錐は

$$
\widehat T_C(0)=\mathbb R_+^2
$$

です。$w\geq0$ なら、任意の $x\in C$ と $t\geq0$ に対して
$x+tw\in C$ となります。
一方、$w_1<0$ なら、始点 $\bar x^k=(0,-1/k)$、
スケール $t_k=1/k^2$ を選ぶと、$w^k\to w$ に対して
$\bar x^k+t_kw^k$ の両成分が十分大きな $k$ で負になり、実行不可能です。
$w_2<0$ の場合も対称的に除外できます。

正則法錐は $\{0\}$ です。
正負両方の座標軸方向が接方向なので、それらすべてとの内積が非正になるのは
ゼロベクトルだけだからです。この接方向による特徴づけは次節で証明します。

近傍の境界点 $(0,-s)$、$(-s,0)$ ($s>0$) では、正則法錐はそれぞれ
左向き、下向きの半直線です。その他の非零の点は内点で、正則法錐は $\{0\}$ です。
これらの極限を取ると、

$$
\boxed{
\begin{aligned}
T_C(0)&=C,&\widehat T_C(0)&=\mathbb R_+^2,\\
\widehat N_C(0)&=\{0\},&
N_C(0)&=\mathbb R_+(-1,0)\cup\mathbb R_+(0,-1).
\end{aligned}}
$$

ここで $\mathbb R_+a=\{\lambda a:\lambda\geq0\}$ です。
$N_C(0)$ は2本の半直線だけで、その間は含みません。
例えば $(-1,-1)\notin N_C(0)$ なので、法錐は非凸です。

## 極錐と、一致の必要十分条件

### 極錐と双極

錐 $K$ の**極錐**を

$$
K^*=\{v:\langle v,w\rangle\leq0\quad\forall w\in K\}
$$

と定義します (式6(14)、p.215)。
半空間の共通部分なので、$K^*$ は閉凸錐です。
また、包含の向きが逆転し、$K_1\subseteq K_2$ なら
$K_2^*\subseteq K_1^*$ です。

系6.21 (p.216) の**双極公式**は、

$$
K^{**}=\operatorname{cl}\operatorname{conv}K
$$

です。$\operatorname{cl}$ は閉包、$\operatorname{conv}$ は凸包です。
したがって、閉凸錐では $K^{**}=K$ ですが、一般の錐では凸化によって情報が変わります。

Wikipediaにも対応する説明があります[^WikiPolar][^WikiBipolar]。
ただし、記号と符号には注意が必要です。

| 文献 | 非正の内積で定義する極錐 | 非負の内積で定義する双対錐 |
| --- | --- | --- |
| 本記事・RW | $K^*$ | 本記事では記号を設けない |
| Wikipediaの「Dual cone and polar cone」 | $K^\circ$ | $K^*$ |

両者は互いに符号を反転した集合です。
また、一般集合のpolar setに現れる上界 $1$ の定義と、ここでの上界 $0$ の極錐を区別します。

### 接錐と法錐の双対関係

4種類の錐の基本関係は、

$$
\boxed{
\widehat N_C(\bar x)=T_C(\bar x)^*,\qquad
\widehat T_C(\bar x)=N_C(\bar x)^*.
}
$$

前者は命題6.5 (p.200)、後者は局所閉性の下での定理6.28(b) (p.220) です。

最適性条件に直接使う前者を証明します。
$v\in\widehat N_C(\bar x)$、$w\in T_C(\bar x)$ とし、
$x^k=\bar x+t_kw^k\in C$、$w^k\to w$ を取ると、

$$
\langle v,w^k\rangle
\leq\frac{o(\|x^k-\bar x\|)}{t_k}\longrightarrow0.
$$

右辺の収束は、$\|x^k-\bar x\|/t_k=\|w^k\|$ が有界なことによります。
よって $\langle v,w\rangle\leq0$ です。

逆に $v\notin\widehat N_C(\bar x)$ なら、ある $\varepsilon>0$ と
$x^k\to_C\bar x$、$x^k\ne\bar x$ に対して

$$
\left\langle v,\frac{x^k-\bar x}{\|x^k-\bar x\|}\right\rangle
\geq\varepsilon
$$

となります。単位ベクトルの部分列を取れば、その極限 $w$ は接方向で、
$\langle v,w\rangle\geq\varepsilon$ です。
必要なら距離が単調減少する部分列を取ることで、接錐の定義の $t_k\downarrow0$ も満たせます。
したがって $v\notin T_C(\bar x)^*$ です。

後者の一般的な証明は、近傍の接錐と法錐を使う定理6.26・命題6.27を要するため、
定理6.28を参照します。

双極公式から、一般に戻せるのは

$$
\widehat N_C(\bar x)^*
=\operatorname{cl}\operatorname{conv}T_C(\bar x)
$$

までです。$\widehat N=T^*$ の両辺の極を取るだけで
$T=\widehat N^*$ としてはいけません。

### Clarke正則性

$C$ が局所閉で $N_C(\bar x)=\widehat N_C(\bar x)$ となるとき、
$C$ は $\bar x$ で**Clarke正則**であるといいます (定義6.4)。
系6.29 (pp.220–221) により、次はすべて同値です。

$$
\begin{aligned}
&N_C(\bar x)=\widehat N_C(\bar x),\\
\Longleftrightarrow\quad&T_C(\bar x)=\widehat T_C(\bar x),\\
\Longleftrightarrow\quad&
\langle v,w\rangle\leq0
\quad\forall v\in N_C(\bar x),\ \forall w\in T_C(\bar x).
\end{aligned}
$$

つまり、近傍から得た法線も、その点のすべての接方向と非正の内積を持つことが、
一致の必要十分条件です。
この場合、$T_C(\bar x)$ と $N_C(\bar x)$ は閉凸錐で、互いに極錐になります。
接錐が凸であることだけでは、正則性を保証しません。

### 一致する例: 円盤と円周

閉凸集合はClarke正則です (定理6.9)。単位円盤の $\bar x=(1,0)$ では、

$$
T_C(\bar x)=\widehat T_C(\bar x)=\{w:w_1\leq0\},\qquad
N_C(\bar x)=\widehat N_C(\bar x)=\mathbb R_+(1,0).
$$

![円盤と、その右端における接錐・法錐](figs/disk_tangent.png)

円周上の経路 $\xi(t)=(\cos t,\sin t)$ は
$[\xi(t)-(1,0)]/t\to(0,1)$ を満たします。
接線方向に直進すると円盤の外に出ても、一次方向としては許されます。

一方、単位円周も滑らかな多様体なのでClarke正則です (例6.8)。
同じ点での接錐は縦の直線、法錐は横の直線です。
円盤では内側へ進めますが、円周では境界上に留まる必要がある、という違いです。

## 一次最適性条件

### 局所最小点で必要となる条件

微分可能な $f$ の $C$ 上の最小化を考えます。
$\bar x$ が局所最小点なら、任意の $w\in T_C(\bar x)$ と、
それを実現する $x^k=\bar x+t_kw^k\in C$ に対して、

$$
0\leq\frac{f(x^k)-f(\bar x)}{t_k}
=\langle\nabla f(\bar x),w^k\rangle
+\frac{o(\|x^k-\bar x\|)}{t_k}
\longrightarrow\langle\nabla f(\bar x),w\rangle.
$$

したがって、定理6.12 (p.207) の一次必要条件は

$$
\boxed{
\langle\nabla f(\bar x),w\rangle\geq0\quad\forall w\in T_C(\bar x)
\iff-\nabla f(\bar x)\in\widehat N_C(\bar x).
}
$$

包含 $\widehat N_C\subseteq N_C$ によって、さらに

$$
\boxed{0\in\nabla f(\bar x)+N_C(\bar x)}
$$

を得ます。Clarke正則なら、この二つの法錐条件は同値です。

一般には後者の方が弱い条件です。
非凸な角の例で $f(x)=x_1$ とすると、
$-\nabla f(0)=(-1,0)\in N_C(0)$ ですが、$\widehat N_C(0)$ には入りません。
実際、$(-t,0)\in C$ へ進むと目的関数は減少します。

正則性があっても、一次条件は最小性の十分条件とは限りません。
例えば $C=\mathbb R$、$f(x)=-x^2$ の原点では勾配はゼロですが、局所最大です。

### 凸集合では法錐を大域的な不等式で表せる

凸集合では、定理6.9 (pp.203–204) により、

$$
\boxed{
N_C(\bar x)=\widehat N_C(\bar x)
=\{v:\langle v,x-\bar x\rangle\leq0\quad\forall x\in C\}.
}
$$

この公式の要点を証明します。
$v\in\widehat N_C(\bar x)$ とし、任意の $x\in C$ を固定します。
凸性から $\bar x+t(x-\bar x)\in C$ ($0<t\leq1$) なので、正則法線の定義を適用し、
$t$ で割って $t\downarrow0$ とすれば
$\langle v,x-\bar x\rangle\leq0$ です。
逆に、この不等式がすべての $x\in C$ で成立すれば、剰余ゼロで正則法線の定義を満たします。

さらに $v\in N_C(\bar x)$ を実現する $x^k,v^k$ を取り、
今得た公式を $x^k$ で使うと、任意の $x\in C$ に対して
$\langle v^k,x-x^k\rangle\leq0$ です。
極限で $\langle v,x-\bar x\rangle\leq0$ となるため、$v\in\widehat N_C(\bar x)$ です。

この公式により、凸集合上の一次条件は

$$
\langle\nabla f(\bar x),x-\bar x\rangle\geq0\quad\forall x\in C
$$

となります。さらに $f$ が凸なら、一次下界から

$$
f(x)\geq f(\bar x)+\langle\nabla f(\bar x),x-\bar x\rangle
\geq f(\bar x)
$$

です。したがって、$C$ と $f$ が凸なら、この条件は大域最小性の必要十分条件です
(定理6.12)。

## 変分条件と変分不等式

### 勾配を一般の写像に置き換える

ここからが例6.13 (p.208) の内容です。
写像 $F:C\to\mathbb R^n$ に対して、

$$
\boxed{\bar x\in C,\qquad0\in F(\bar x)+N_C(\bar x)}
$$

を $C,F$ に対する**変分条件 (variational condition)** と呼びます。
これは $-F(\bar x)\in N_C(\bar x)$ という意味です。
$F=\nabla f$ とすれば、先ほどの一次最適性条件になります。

$C$ が凸なら、法錐の公式によって

$$
\begin{aligned}
0\in F(\bar x)+N_C(\bar x)
&\iff\langle-F(\bar x),x-\bar x\rangle\leq0\quad\forall x\in C\\
&\iff\boxed{\langle F(\bar x),x-\bar x\rangle\geq0\quad\forall x\in C}.
\end{aligned}
$$

これが**変分不等式 (variational inequality)** です。
ここでは、$\bar x\in C$ という実行可能性も条件に含めます。

$\bar x$ を固定すると、これは線形関数

$$
\ell_{\bar x}(x)=\langle F(\bar x),x\rangle
$$

が $C$ 上で $\bar x$ において最小になる、という意味です。
ただし、この線形関数自体が未知の解 $\bar x$ に依存しています。
一つの固定した線形最小化問題を解けばよい、という主張ではありません。

$F$ が勾配であることも、連続であることも、この代数的な同値関係には不要です。
一方、解の存在、一意性、反復法の収束には別途仮定が必要です。
また、非凸集合の法錐は上の大域的な不等式では表せないため、
一般集合の変分条件と、この変分不等式を無条件に同一視してはいけません。

### 最適化より広い問題形式

$F=\nabla f$ なら、変分不等式は凸集合上の一次最適性条件です。
$f$ も凸なら、最小化問題そのものと同値になります。

しかし、一般の $F$ に対して、$F=\nabla f$ となる目的関数が存在するとは限りません。
例えば、記事の説明例として

$$
C=\mathbb R^2,\qquad F(x_1,x_2)=(-x_2,x_1)
$$

を考えます。もし $F=\nabla f$ なら、$F$ が $C^1$ 級なので $f$ は $C^2$ 級であり、
混合偏微分の対称性によって

$$
\frac{\partial F_1}{\partial x_2}
=\frac{\partial F_2}{\partial x_1}
$$

となるはずですが、左辺は $-1$、右辺は $1$ で矛盾します。

それでも変分不等式は定義できます。
$C=\mathbb R^2$ では $N_C(\bar x)=\{0\}$ なので、条件は $F(\bar x)=0$、
すなわち $\bar x=0$ です。
これは $F$ を目的関数の勾配とする最小化への帰着ができない例です。
同じ解集合を持つ別の最小化問題を作れない、という意味ではありません。

## 非負直交錐では相補性になる

### 半直線の法錐を計算する

$C=\mathbb R_+=[0,\infty)$ とします。
凸集合の法錐公式によれば、$s>0$ では両方向へ動けるため法線はゼロだけです。
$s=0$ では $v(t-0)\leq0$ がすべての $t\geq0$ で必要なので、$v\leq0$ です。

$$
N_{\mathbb R_+}(s)=
\begin{cases}
\{0\},&s>0,\\
(-\infty,0],&s=0.
\end{cases}
$$

これは原著の例6.10 (pp.204–205) の半直線の場合です。

### 成分ごとの条件を導く

次に $C=\mathbb R_+^n$ とします。
法錐公式の不等式で一成分だけを動かすと、

$$
v\in N_C(\bar x)
\iff
\begin{cases}
v_i=0,&\bar x_i>0,\\
v_i\leq0,&\bar x_i=0
\end{cases}
\quad(i=1,\ldots,n).
$$

逆に、この成分条件があれば、各項 $v_i(x_i-\bar x_i)$ は非正なので、
和を取ることで法錐の不等式も成立します。

$v=-F(\bar x)$ を代入すると、変分条件は

$$
\begin{cases}
F_i(\bar x)=0,&\bar x_i>0,\\
F_i(\bar x)\geq0,&\bar x_i=0
\end{cases}
$$

となります。まとめると、例6.13の**相補性条件**は

$$
\boxed{
0\in F(\bar x)+N_{\mathbb R_+^n}(\bar x)
\iff
\bar x\geq0,\quad F(\bar x)\geq0,\quad
\bar x_iF_i(\bar x)=0\quad\forall i.
}
$$

ベクトル不等式は成分ごとです。この条件を
$0\leq\bar x\perp F(\bar x)\geq0$ とも書きます。
両ベクトルが非負なので、各成分の積が非負であり、
成分ごとの積ゼロは $\langle\bar x,F(\bar x)\rangle=0$ とも同値です。

正の変数では対応する $F_i$ がゼロであり、$F_i$ が正なら対応する変数がゼロです。
両方がゼロの場合も許します。

### 変分不等式から直接確かめる

同じ結論を、変分不等式
$\langle F(\bar x),x-\bar x\rangle\geq0$ ($x\geq0$) からも導けます。

$x=\bar x+te_i$ ($t>0$) とすれば $F_i(\bar x)\geq0$ です。
さらに $\bar x_i>0$ なら、$x=\bar x-te_i$ ($0<t\leq\bar x_i$) も許されるので、
$F_i(\bar x)\leq0$、したがって $F_i(\bar x)=0$ です。

逆に、非負性と相補性から、任意の $x\geq0$ に対して

$$
\langle F(\bar x),x-\bar x\rangle
=\sum_i F_i(\bar x)x_i-\sum_iF_i(\bar x)\bar x_i
=\sum_iF_i(\bar x)x_i\geq0
$$

となります。

### 最適化の具体例

記事の説明例として、

$$
f(x)=\frac12(x_1-1)^2+\frac12(x_2+2)^2,\qquad x\in\mathbb R_+^2
$$

を考えます。$F=\nabla f=(x_1-1,x_2+2)$ です。
相補性条件は

$$
x_1\geq0,\quad x_1-1\geq0,\quad x_1(x_1-1)=0,
$$

$$
x_2\geq0,\quad x_2+2\geq0,\quad x_2(x_2+2)=0.
$$

第1式群から $x_1=1$、第2式群から $x_2=0$ となります。
解 $\bar x=(1,0)$ では $F(\bar x)=(0,2)$ です。
目的関数は第2成分を負へ動かせば減りますが、その方向は制約によって禁止されています。
$f$ は凸なので、この条件は大域最適性も保証します。

## 射影による固定点表示

### 射影と近接法線

非空閉集合への最近点射影を、集合値の記法で

$$
P_C(z)=\operatorname*{argmin}_{x\in C}\frac12\|x-z\|^2
$$

とします。$\bar x\in P_C(z)$ なら、一次必要条件から

$$
z-\bar x\in\widehat N_C(\bar x)
$$

です。このベクトルの非負倍を**近接法線**と呼びます (例6.16、pp.212–213)。

![円盤への最近点射影と近接法線](figs/projection.png)

近接法線 $v$ は、ある $\tau>0$ について
$\bar x\in P_C(\bar x+\tau v)$ となるベクトルとも表せます。
距離の二乗を展開すると、これは

$$
\langle v,x-\bar x\rangle
\leq\frac{1}{2\tau}\|x-\bar x\|^2\quad\forall x\in C
$$

と同値です。右辺が二次の大きさなので、正則法線の条件も従います。
ただし、非凸集合では、正則法線がすべて近接法線になるとは限りません
(原著のFig. 6-12)。

### 閉凸集合では必要十分条件になる

$C$ が凸なら、命題6.17 (p.213) によって

$$
\boxed{\bar x\in P_C(z)\iff z-\bar x\in N_C(\bar x)}
$$

となります。必要性はすでに示しました。
十分性は、$v=z-\bar x\in N_C(\bar x)$ とすると、任意の $x\in C$ に対し

$$
\begin{aligned}
\|x-z\|^2
&=\|\bar x-z\|^2+\|x-\bar x\|^2
-2\langle v,x-\bar x\rangle\\
&\geq\|\bar x-z\|^2+\|x-\bar x\|^2
\end{aligned}
$$

となることから分かります。$x\ne\bar x$ では最後の項が正なので、射影は一意です。
以降、閉凸集合の射影はその唯一の点として書きます。

### 変分不等式の固定点条件

非空閉凸集合では、任意の $\alpha>0$ に対して

$$
\begin{aligned}
\bar x=P_C\bigl(\bar x-\alpha F(\bar x)\bigr)
&\iff-\alpha F(\bar x)\in N_C(\bar x)\\
&\iff-F(\bar x)\in N_C(\bar x)\\
&\iff0\in F(\bar x)+N_C(\bar x).
\end{aligned}
$$

2番目の同値は法錐が錐であることによります。
したがって、ここまでの関係は

$$
\boxed{
\begin{aligned}
0\in F(\bar x)+N_C(\bar x)
&\iff\bar x\in C,\quad
\langle F(\bar x),x-\bar x\rangle\geq0\quad\forall x\in C\\
&\iff\bar x=P_C\bigl(\bar x-\alpha F(\bar x)\bigr)
\end{aligned}
}
$$

です。この固定点表示は命題6.17からの帰結です。

特に $C=\mathbb R_+^n$ では、射影は成分ごとの $\max\{0,z_i\}$ なので、
相補性は

$$
\bar x_i=\max\{0,\bar x_i-\alpha F_i(\bar x)\}\quad\forall i
$$

とも書けます。正の $\bar x_i$ では $F_i(\bar x)=0$、
ゼロの $\bar x_i$ では $F_i(\bar x)\geq0$ が再び得られます。

$F=\nabla f$ なら、この写像は射影勾配法の更新に現れます。
ここで示したのは解と固定点の同値であり、
反復 $x^{k+1}=P_C(x^k-\alpha F(x^k))$ の収束を保証するものではありません。

## 補足: Lagrange乗数とKKTの相補性

例6.13の相補性と、KKT条件の相補性は、どちらも半直線の法錐から生じます。
ただし、前者の変数 $x_i$ と、後者の制約の余裕 $-g_i(x)$ は区別します。

$C^1$ 級の制約 $g_i(x)\leq0$、$h_j(x)=0$ を持つ問題を考えます。
定理6.14・系6.15 (pp.208–212) の特殊形として、次の制約想定を置きます。

$$
\left.
\begin{aligned}
\sum_{i\in I(\bar x)}\lambda_i\nabla g_i(\bar x)
+\sum_j\mu_j\nabla h_j(\bar x)&=0,\\
\lambda_i&\geq0
\end{aligned}
\right\}
\ \Longrightarrow\ \lambda=0,\ \mu=0,
$$

ここで $I(\bar x)=\{i:g_i(\bar x)=0\}$ です。
つまり、目的関数の勾配を含まない同次の乗数式には、非零の乗数がないと仮定します。
この仮定の下で、法錐は

$$
N_C(\bar x)=
\left\{\sum_{i\in I(\bar x)}\lambda_i\nabla g_i(\bar x)
+\sum_j\mu_j\nabla h_j(\bar x):\lambda_i\geq0\right\}
$$

と表せます。ここでは定理6.14のこの特殊形を用い、一般形の証明には立ち入りません。

一次必要条件 $-\nabla f(\bar x)\in N_C(\bar x)$ に代入し、
非活性制約の乗数をゼロとして追加すると、KKT条件は

$$
\begin{aligned}
g_i(\bar x)&\leq0,&h_j(\bar x)&=0,\\
\nabla f(\bar x)+\sum_i\lambda_i\nabla g_i(\bar x)
+\sum_j\mu_j\nabla h_j(\bar x)&=0,\\
\lambda_i&\geq0,&\lambda_i g_i(\bar x)&=0.
\end{aligned}
$$

相補性部分は $0\leq\lambda\perp-g(\bar x)\geq0$ です。
非活性なら余裕 $-g_i(\bar x)>0$ なので乗数はゼロです。
等式制約の乗数には符号制限がありません。
一般の非凸問題では、これらは局所最小点における必要条件です。

## 補足: Boumalの接空間・Riemann勾配との対応

境界のない滑らかな埋め込み部分多様体 $M\subseteq\mathbb R^n$ では、
本記事の接錐・法錐は、微分幾何の接空間・法空間に帰着します
(RWの例6.8、p.203)。
局所的に $M=\{x:H(x)=0\}$ と書け、$DH(x)$ が行フルランクなら、

$$
T_M(x)=\widehat T_M(x)=\ker DH(x),\qquad
N_M(x)=\widehat N_M(x)=\operatorname{range}DH(x)^\top.
$$

Boumal[^Boumal] の定義3.14では、接ベクトルを滑らかな曲線の速度として定義し、
定理3.15で $T_xM=\ker DH(x)$ を示します。
定義3.16の接空間 $T_xM$ と、法空間 $N_xM=(T_xM)^\perp$ は、
上の $T_M(x)$ と $N_M(x)$ にそれぞれ対応します。
RWの例6.8のsmoothは $C^1$ 級ですが、Boumalではより強い滑らかさを仮定しています。

さらに、周囲のEuclid計量を誘導したRiemann部分多様体では、
命題3.61により、$f:M\to\mathbb R$ の滑らかな拡張 $\bar f$ に対して

$$
\operatorname{grad}f(x)=\operatorname{Proj}_{T_xM}\nabla\bar f(x).
$$

したがって、

$$
\boxed{
-\nabla\bar f(x)\in N_M(x)
\iff\operatorname{grad}f(x)=0.
}
$$

これはBoumalの定義4.4・命題4.5–4.6の停留条件と一致します。
接空間では $w$ と $-w$ の両方が許されるため、
$\langle\nabla\bar f(x),w\rangle\geq0$ をすべての接方向に要求すると、
実際にはすべての内積がゼロになります。
不等式制約の境界で片側の条件が残る場合との違いです。

なお、多様体は一般に凸集合ではありません。
この停留条件を、すべての $y\in M$ に対する大域的な不等式
$\langle\nabla\bar f(x),y-x\rangle\geq0$ と置き換えることはできません。

## 参考文献

[^RW]: R. Tyrrell Rockafellar and Roger J.-B. Wets,
    *Variational Analysis*, Springer, 1998, Chapter 6.
    [DOI](https://doi.org/10.1007/978-3-642-02431-3)、
    [著者公開版](https://sites.math.washington.edu/~rtr/papers/rtr169-VarAnalysis-RockWets.pdf)。
    本記事では同フォルダーの `variational_analysis_6.pdf` のA–F節を参照。
    中心となるのは定理6.12、例6.13、命題6.17です。

[^WikiPolar]: Wikipedia,
    [Dual cone and polar cone](https://en.wikipedia.org/wiki/Dual_cone_and_polar_cone)。
    「Properties」「Polar cone」を参照。2026-11-06閲覧。

[^WikiBipolar]: Wikipedia,
    [Bipolar theorem](https://en.wikipedia.org/wiki/Bipolar_theorem#Statement_in_convex_analysis)。
    「Statement in convex analysis」「Special case」を参照。2026-11-06閲覧。

[^Boumal]: Nicolas Boumal,
    *An Introduction to Optimization on Smooth Manifolds*,
    Cambridge University Press, 2023.
    [著者公開ページ](https://www.nicolasboumal.net/book/)、
    [DOI](https://doi.org/10.1017/9781009166164)。
    定義3.14・3.16、定理3.15、命題3.61、定義4.4、命題4.5–4.6を参照。
    手元の公開前版と出版版ではページ番号が異なるため、定義・定理番号で指定しています。

掲載図は `make_figures.py` で生成しています。
再生成にはリポジトリ直下で
`uv run --offline --no-sync --no-python-downloads python 20261105_/make_figures.py`
を実行して下さい。
