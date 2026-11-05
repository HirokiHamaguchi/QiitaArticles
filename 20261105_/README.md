# 接錐・法錐と制約付き最適化

制約付き最適化では、最適解であっても勾配がゼロになるとは限りません。
例えば $\min_{x\geq0}x$ の最適解は $x=0$ ですが、目的関数の微分は $1$ です。
目的関数が減少する方向へ、制約を守って動けないためです。

この「動ける方向」を表すのが**接錐**、それと対になるのが**法錐**です。
本記事では *Variational Analysis*[^RW] 第6章に沿って、定義と具体例、
Clarke正則性、最適性条件との関係を解説します。
定理番号は原著のもので、図は本文の具体例を作図したものです。

以下では $C\subseteq\mathbb{R}^n$、$\bar x\in C$ とします。
特に断らない限り $C$ は閉集合とします
(原著の多くの結果では、$\bar x$ の近傍で閉であるという局所閉性で十分です)。
$x^k\to_C\bar x$ は、$x^k\in C$ かつ $x^k\to\bar x$ を表します。

## 接錐 (Tangent Cone)

### 定義

$\bar x$ における**接錐**は、実行可能な点列から得られる一次方向の集合です (定義6.1)。

$$
T_C(\bar x)
=\left\{w:\exists\,x^k\to_C\bar x,\ t_k\downarrow0,
\ \frac{x^k-\bar x}{t_k}\to w\right\}.
$$

$x^k=\bar x+t_kw+o(t_k)$ と近似できればよいので、
直線 $\bar x+tw$ 自体が実行可能である必要はありません。
$T_C(\bar x)$ は閉錐ですが、一般には凸ではありません。

### 例: 円盤の境界

単位円盤 $C=\{x:\|x\|\leq1\}$ の $\bar x=(1,0)$ では、

$$
T_C(\bar x)=\{(w_1,w_2):w_1\leq0\}.
$$

![円盤と、その右端における接錐・法錐](figs/disk_tangent.png)

左が集合 $C$、右がベクトルの集合である錐です。青が接錐、赤が後述する法錐です。
右図の錐は原点を頂点に描いています。

例えば $w=(0,1)$ へ直進すると円盤の外に出ますが、
円周上の経路 $\xi(t)=(\cos t,\sin t)$ を使うと、

$$
\frac{\xi(t)-(1,0)}{t}
=\left(\frac{\cos t-1}{t},\frac{\sin t}{t}\right)\to(0,1).
$$

したがって $w\in T_C(\bar x)$ です。接線方向も、一次近似としては許されます。

### 集合の拡大としての解釈

命題6.2によれば、

$$
T_C(\bar x)=\limsup_{t\downarrow0}\frac{C-\bar x}{t}.
$$

ここで $\limsup$ は集合の**外極限**です。
$\bar x$ を原点に移して $1/t$ 倍し、あるスケールの列で極限として見える点を集めます。

例えば $C=\{(x,y):y\geq x^2\}$、$\bar x=0$ なら、

$$
\frac Ct=\{(u,v):v\geq tu^2\}
\ \longrightarrow\ \{(u,v):v\geq0\}=T_C(0).
$$

![放物線のエピグラフの拡大](figs/magnification.png)

図は左から $t=1,1/4,1/16$ です。灰色が集合で、$t\downarrow0$ に伴って上半平面に近づきます。

すべての接方向を、ある経路 $\xi:[0,\varepsilon]\to C$ の右微分
$\xi'_+(0)$ として実現できるとき、$C$ は**幾何学的に導出可能**であるといいます。
これは上の外極限と内極限が一致することに相当します (定義6.1、命題6.2)。
点列の定義では都合のよい $t_k$ を選べますが、右微分ではすべての十分小さい $t$ に対応する必要があります。

## 正則法錐と法錐 (Normal Cones)

### 二つの定義

**正則法錐 (regular normal cone)** は、微小な実行可能変位に対して
一次の精度で内積が正にならないベクトルを集めます (定義6.3)。

$$
\widehat N_C(\bar x)
=\left\{v:\langle v,x-\bar x\rangle
\leq o(\|x-\bar x\|)\quad(x\to_C\bar x)\right\}.
$$

命題6.5による同値な表現は、

$$
\boxed{\widehat N_C(\bar x)
=\{v:\langle v,w\rangle\leq0\quad\forall w\in T_C(\bar x)\}.}
$$

すべての接方向との内積が非正になるという条件なので、正則法錐は常に閉凸錐です。

一方、**法錐 (limiting normal cone)** は、近傍の正則法線の極限も含めます。

$$
N_C(\bar x)
=\left\{v:\exists\,x^k\to_C\bar x,\ v^k\to v,
\ v^k\in\widehat N_C(x^k)\right\}.
$$

常に $\widehat N_C(\bar x)\subseteq N_C(\bar x)$ ですが、
$N_C(\bar x)$ は凸とは限りません。
この法錐は、$x^k\to_C\bar x$、$v^k\in N_C(x^k)$、$v^k\to v$ から
$v\in N_C(\bar x)$ を導けるため、摂動や極限を扱うのに適しています (命題6.6)。

円盤の右端では、二つの法錐は一致し、右向きの半直線になります。

$$
N_C(1,0)=\widehat N_C(1,0)=\{(\lambda,0):\lambda\geq0\}.
$$

### 例: 非凸な角

次の集合を原点で考えます。

$$
C=\{(x_1,x_2):x_1\geq0\}\cup\{(x_1,x_2):x_2\geq0\}.
$$

![非凸な角における4種類の錐](figs/irregular_corner.png)

左上の灰色部分が $C$ です。$C$ 自体が閉錐なので $T_C(0)=C$ です。
横軸と縦軸の両向きが接方向に入るため、正則法線はゼロしかありません。

一方、$(0,-s)$ ($s>0$) の正則法線は左向き、$(-s,0)$ の正則法線は下向きです。
$s\downarrow0$ とすれば、

$$
\widehat N_C(0)=\{0\},\qquad
N_C(0)=\mathbb{R}_+(-1,0)\cup\mathbb{R}_+(0,-1).
$$

ただし $\mathbb{R}_+a=\{\lambda a:\lambda\geq0\}$ です。
図の右下には2本の半直線だけがあり、その間の領域は含みません。
例えば $(-1,-1)\notin N_C(0)$ なので、この法錐は非凸です。

## Clarke正則性と接錐・法錐の双対性

### 正則接錐

**正則接錐** $\widehat T_C(\bar x)$ は、任意の始点列 $\bar x^k\to_C\bar x$ と
任意の $t_k\downarrow0$ に対して、$x^k\in C$ を選んで

$$
\frac{x^k-\bar x^k}{t_k}\to w
$$

とできる方向 $w$ の集合です (定義6.25)。Clarke tangent cone とも呼ばれます。
始点やスケールをどう動かしても対応する必要があるため、
$\widehat T_C(\bar x)\subseteq T_C(\bar x)$ です。正則接錐は常に閉凸錐です。

先ほどの非凸な角では、$\widehat T_C(0)=\mathbb{R}_+^2$ です (図の右上)。
右上へ進む方向なら、どの始点からも集合内に留まれます。
例えば左向きの方向は原点では接方向ですが、始点 $(0,-1/k)$ と
スケール $t_k=1/k^2$ では、$o(t_k)$ の補正を加えても実行可能になりません。

### 極錐との関係

錐 $K$ の**極錐 (polar cone)** を

$$
K^*=\{v:\langle v,w\rangle\leq0\quad\forall w\in K\}
$$

と定義します。本記事は原著の $\leq0$ の符号を採用します。
文献[^BV]の双対錐は $\geq0$ なので符号が逆です。

定理6.28による、4種類の錐の基本関係は、

$$
\boxed{\widehat N_C(\bar x)=T_C(\bar x)^*,\qquad
\widehat T_C(\bar x)=N_C(\bar x)^*.}
$$

一般の接錐と一般の法錐が、そのまま互いに極錐になるわけではありません。

局所閉集合で $N_C(\bar x)=\widehat N_C(\bar x)$ が成立するとき、
$C$ は $\bar x$ で **Clarke正則**といいます (定義6.4)。
系6.29・6.30から、この場合は

$$
T_C(\bar x)=\widehat T_C(\bar x),\qquad
N_C(\bar x)=T_C(\bar x)^*,\qquad T_C(\bar x)=N_C(\bar x)^*
$$

となります。二つの錐は閉凸錐となり、幾何学的導出可能性も従います。
非凸な角の例はClarke正則ではありません。

### 滑らかな多様体と凸集合

滑らかな多様体と閉凸集合はClarke正則です。
$C=\{x:F(x)=0\}$、$F$ が $C^1$ 級で、ヤコビ行列 $DF(\bar x)$ が行フルランクなら、

$$
T_C(\bar x)=\ker DF(\bar x),\qquad
N_C(\bar x)=\operatorname{range}DF(\bar x)^\top
$$

です (例6.8)。また、閉凸集合なら、

$$
T_C(\bar x)=\operatorname{cl}\operatorname{cone}(C-\bar x),\qquad
N_C(\bar x)=\{v:\langle v,x-\bar x\rangle\leq0\quad\forall x\in C\}
$$

です (定理6.9。$\operatorname{cl}$ は閉包)。

例えば単位円**周**の $(1,0)$ では、接錐は縦の直線、法錐は横の直線です。
円**盤**の接錐が半平面、法錐が半直線であることと区別して下さい。

## 最適性条件とKKT条件

### 一次最適性条件

微分可能な $f$ に対する問題 $\min_{x\in C}f(x)$ を考えます。
$\bar x$ が局所最小点なら、接方向を実現する点列について、

$$
0\leq\frac{f(x^k)-f(\bar x)}{t_k}
\longrightarrow\langle\nabla f(\bar x),w\rangle.
$$

したがって、すべての接方向について目的関数が一次で減少しないこと、すなわち

$$
\boxed{-\nabla f(\bar x)\in\widehat N_C(\bar x)}
\quad\Longrightarrow\quad
\boxed{0\in\nabla f(\bar x)+N_C(\bar x)}
$$

が必要です (定理6.12)。Clarke正則なら二つの条件は同値です。
さらに $C$ と $f$ がともに凸なら、大域最適性の必要十分条件になります。
実際、法錐の条件と凸関数の一次下界から、

$$
f(x)\geq f(\bar x)+\langle\nabla f(\bar x),x-\bar x\rangle
\geq f(\bar x)\qquad(x\in C).
$$

非凸の場合には、法錐による条件だけで最適とはいえません。
例えば先ほどの非凸な角で $f(x)=x_1$ とすると、$-\nabla f(0)=(-1,0)\in N_C(0)$ ですが、
$(-t,0)\in C$ へ進めば目的関数は減少します。

### 多面体の例

多面体 $C=\{x:a_i^\top x\leq\alpha_i,\ i=1,\ldots,m\}$ では、
活性制約の添字集合 $I(\bar x)=\{i:a_i^\top\bar x=\alpha_i\}$ を用いて、

$$
T_C(\bar x)=\{w:a_i^\top w\leq0\quad\forall i\in I(\bar x)\},
$$

$$
N_C(\bar x)=\left\{\sum_{i\in I(\bar x)}\lambda_i a_i:\lambda_i\geq0\right\}
$$

と計算できます (定理6.46)。非活性制約はその点の近傍で余裕があるため、接方向を制限しません。

![三角形と、頂点における接錐・法錐](figs/polyhedron.png)

図の $C=\{(x,y):x\geq0,y\geq0,x+y\leq1\}$ の $\bar x=(0,1)$ では、
活性なのは $-x\leq0$ と $x+y-1\leq0$ です。よって、

$$
T_C(\bar x)=\{w:w_1\geq0,\ w_1+w_2\leq0\},\qquad
N_C(\bar x)=\{\lambda(-1,0)+\mu(1,1):\lambda,\mu\geq0\}.
$$

中央と右は原点を頂点とする錐です。
例えば $f(x,y)=x-y$ なら、$-\nabla f=(-1,1)=2(-1,0)+(1,1)$ が法錐に入ります。
凸問題なので、$\bar x$ は大域最小点です。

### 非線形制約と制約想定

制約が $C^1$ 級の関数による $g_i(x)\leq0$、$h_j(x)=0$ の場合も、
適切な制約想定の下では、活性不等式の勾配の非負結合と等式の勾配の線形結合で法錐を表せます。
これを最適性条件に代入すると、実行可能性に加え、

$$
\begin{aligned}
\nabla f(\bar x)+\sum_i\lambda_i\nabla g_i(\bar x)
+\sum_j\mu_j\nabla h_j(\bar x)&=0,\\
\lambda_i\geq0,\qquad \lambda_i g_i(\bar x)&=0
\end{aligned}
$$

というKKT条件を得ます (定理6.14、系6.15)。
非活性制約の乗数はゼロです。凸最適化との対応は文献[^BV] Section 5.5.3も参照して下さい。

代表的な十分条件はMangasarian–Fromovitz制約想定 (MFCQ) です (例6.40)。
等式制約の勾配が線形独立であり、ある方向 $d$ が

$$
\langle\nabla h_j(\bar x),d\rangle=0\quad\forall j,\qquad
\langle\nabla g_i(\bar x),d\rangle<0\quad\forall i\in I(\bar x)
$$

を満たすことを要求します。等式の一次近似を保ちながら、活性不等式の内側へ同時に入れるという条件です。

このような仮定を無条件に省くことはできません。
$\min_x x$、制約 $x^2\leq0$ では、唯一の実行可能点 $0$ が最適解ですが、
KKT条件は $1+\lambda\cdot0=0$ となり成立しません。
集合の法錐は $\mathbb{R}$ でも、制約関数の勾配はゼロで、その法錐を表せないためです。

## 射影と近接法線

非空閉集合への最近点射影を $P_C(z)=\operatorname*{argmin}_{x\in C}\|x-z\|^2/2$ とします。
$\bar x\in P_C(z)$ なら、射影問題の一次条件から、
$z-\bar x\in\widehat N_C(\bar x)$ です。このベクトルの非負倍を**近接法線**と呼びます (例6.16)。

![円盤への最近点射影と近接法線](figs/projection.png)

図では $C$ が単位円盤、$z=(1.8,0)$、$\bar x=(1,0)$ です。
破線の円の内部は $C$ と交わらず、接点から中心へのベクトルが近接法線になります。
一般集合ではすべての正則法線が近接法線になるとは限りませんが、
非空閉凸集合では、命題6.17から

$$
\boxed{\bar x=P_C(z)\quad\Longleftrightarrow\quad z-\bar x\in N_C(\bar x).}
$$

補足として、閉凸集合では指示関数 $\delta_C$ の近接作用素が $P_C$ なので、
射影勾配法は近接勾配法の特殊例です[^PB]。
上の同値関係に $z=\bar x-\alpha\nabla f(\bar x)$ を代入すると、$\alpha>0$ に対して、

$$
\bar x=P_C(\bar x-\alpha\nabla f(\bar x))
\quad\Longleftrightarrow\quad
0\in\nabla f(\bar x)+N_C(\bar x).
$$

一次最適性条件は、射影勾配法の固定点条件にもなっています。
これは固定点の特徴づけであり、任意のステップ幅での反復収束を主張するものではありません。

## 後半の結果: 計算公式を使うときの注意

原著G–I節の内容から、基本的な注意点を挙げます。

- **接方向と直進できる方向は異なる**: 局所後退錐 $R_C(\bar x)$ は、
  近傍のどの実行可能点からも、共通の小さい時間だけ直進できる方向の集合です。
  円盤の右端では $R_C(1,0)=\{w:w_1<0\}\cup\{0\}$ で、接線方向は入りません。
  局所閉性の下で $\operatorname{int}R_C=\operatorname{int}\widehat T_C$ です (定理6.36)。
- **凸化すると情報が変わる**: Clarke法錐は $\operatorname{cl}\operatorname{conv}N_C$ です。
  非凸な角の例では、2本の半直線の間が埋まり、$(-1,-1)$ も含まれます。
  正則法錐 $\widehat N_C$ とは別のものです (演習6.38)。
- **共通部分の公式には仮定が必要**: $C=C_1\cap C_2$ なら
  $T_C\subseteq T_{C_1}\cap T_{C_2}$ ですが、等号とは限りません。
  各集合がClarke正則で、$v_i\in N_{C_i}(\bar x)$、$v_1+v_2=0$ から
  $v_1=v_2=0$ が従うなら、$T_C=T_{C_1}\cap T_{C_2}$、
  $N_C=N_{C_1}+N_{C_2}$ となります (定理6.42)。

最後の注意点の例が、$C_1=\{(x,y):y\geq x^2\}$ と $C_2=\{(x,y):y\leq-x^2\}$ です。

![接し合う二つの凸集合](figs/intersection.png)

共通部分は原点だけなので $T_{C_1\cap C_2}(0)=\{0\}$ ですが、
各接錐の共通部分は破線の横軸です。上下の非ゼロ法線が打ち消し合うため、上記の仮定は満たされません。

## 参考文献

[^RW]: R. Tyrrell Rockafellar and Roger J.-B. Wets,
    *Variational Analysis*, Springer, 1998, Chapter 6, pp. 196–237.
    [DOI](https://doi.org/10.1007/978-3-642-02431-3)、
    [著者公開版](https://sites.math.washington.edu/~rtr/papers/rtr169-VarAnalysis-RockWets.pdf)。
    本記事は同フォルダーの `978-3-642-02431-3_6.pdf` に基づきます。

[^BV]: Stephen Boyd and Lieven Vandenberghe,
    *Convex Optimization*, Cambridge University Press, 2004.
    [著者公開本文](https://www.seas.ucla.edu/~vandenbe/cvxbook/bv_cvxbook.pdf)。
    Section 2.6.1 (双対錐)、Section 5.5.3 (KKT条件) を参照。

[^PB]: Neal Parikh and Stephen Boyd, “Proximal Algorithms”,
    *Foundations and Trends in Optimization*, 1(3), 2014.
    [著者公開本文](https://stanford.edu/~boyd/papers/pdf/prox_algs.pdf)、
    [DOI](https://doi.org/10.1561/2400000003)。
    Sections 1.2, 4.2 (射影・近接作用素・射影勾配法) を参照。

図は `make_figures.py` で生成しています。再生成にはリポジトリ直下で
`uv run --offline --no-sync --no-python-downloads python 20261105_/make_figures.py`
を実行して下さい。
