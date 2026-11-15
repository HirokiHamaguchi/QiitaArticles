# 統計検定

この記事は、自分が統計検定1級を受験した際に勉強したことの個人的な備忘録です。

本記事で「統計学」と書いたとき、基本的には「増訂版 日本統計学会公式認定 統計検定1級対応 統計学」(日本統計学会 編、東京図書、2023年)を参照しています。節の名前も、この本に一部準拠しています。

## 統計数理

### 確率と確率変数

#### 歪度・尖度

統計学 p. 18

[Wiki](https://en.wikipedia.org/wiki/Skewness)

歪度:

$$
\frac{\mathbb{E}[(X-\mathbb{E}[X])^3]}{\mathrm{Var}(X)^{3/2}}.
$$

尖度:

$$
\frac{\mathbb{E}[(X-\mathbb{E}[X])^4]}{\mathrm{Var}(X)^{2}}.
$$

正規分布での値を0にするために、尖度から3を引いた値を用いることも。

指数の具体的な値を直接憶える必要はなく、standardized $n$-th moment に、$n=3,4$ を代入したものとして導出出来る:

$$
\mathbb{E}\left[\left(\frac{X-\mathbb{E}[X]}{\sigma}\right)^n\right]
= \frac{\mathbb{E}[(X-\mathbb{E}[X])^n]}{\mathrm{Var}(X)^{n/2}}.
$$

#### 偏相関係数

統計学 p. 19

[高校数学の美しい物語](https://manabitimes.jp/math/1400)

確率変数を $X,Y,Z$ とする。$X$ の影響を除いたうえでの $Y,Z$ の相関係数を、偏相関係数と呼ぶ:

$$
\rho(Y,Z\mid X)=\frac{\rho_{YZ}-\rho_{XY}\rho_{XZ}}{\sqrt{(1-\rho_{XY}^2)(1-\rho_{XZ}^2)}}.
$$

これは、回帰直線 $\hat Y = a X + b$ と $\hat Z = c X + d$ を求め、$X$ の影響を除いた $Y$ と $Z$、すなわち残差 $Y-\hat Y$ と $Z-\hat Z$ の相関係数を求めることで導出される。

#### 最小二乗法による回帰直線

[高校数学の美しい物語](https://manabitimes.jp/math/942)

最小二乗法による回帰直線の式 $y=Ax+B$ は、次を満たす:

$$
\text{傾き: } A = \frac{\mathrm{Cov}(X,Y)}{\sigma_X^2},\quad
\text{切片: } B = \mu_Y - A\mu_X.
$$

傾きと共分散が同符号で、平均同士のペア $(\mu_X,\mu_Y)$ を通ることなどが見てとれる。

#### 連続修正

統計学 p.27

[Wiki](https://ja.wikipedia.org/wiki/%E9%80%A3%E7%B6%9A%E6%80%A7%E8%A3%9C%E6%AD%A3)

ベルヌーイ試行の二項分布を正規分布で近似する際に、$P(X\leq k)$ を $P(Y\leq k+0.5)$ で近似することなどを指す。

### 種々の確率分布

#### 危険率

統計学 p.38

確率密度関数 $f(x)$ と累積分布関数 $F(x)$ に対して、危険率 (hazard rate) は次のように定義される:

$$
r(x) = \frac{f(x)}{1-F(x)}.
$$

あるいは、次のようにも定義される:

$$
r(x) = \lim_{\Delta x\downarrow 0}\frac{\mathrm{Pr}(x<X\leq x+\Delta x\mid X>x)}{\Delta x}.
$$

これらは、次のように同値性が示される:

$$
\begin{align*}
r(x) &= \lim_{\Delta x\downarrow 0}\frac{\mathrm{Pr}(x<X\leq x+\Delta x\mid X>x)}{\Delta x}\\
     &= \lim_{\Delta x\downarrow 0}\frac{\mathrm{Pr}(x<X\leq x+\Delta x,\ X>x)}{\Delta x\mathrm{Pr}(X>x)} && (\text{条件付き確率の定義})\\
        &= \lim_{\Delta x\downarrow 0}\frac{F(x+\Delta x)-F(x)}{\Delta x} \frac{1}{(1-F(x))}\\
        &= \frac{f(x)}{1-F(x)}.
\end{align*}
$$

指数分布でこれを計算すると、
$$
r(x) = \frac{\lambda e^{-\lambda x}}{1-(1-e^{-\lambda x})} = \lambda
$$
と一定になる。

#### Weibull分布とGompertz分布

統計学 p.42

危険率が $r(x)=c x^b$ の形で表されるとき、Weibull(ワイブル)分布に従う。

危険率が $r(x)=c \exp(b x)$ の形で表されるとき、Gompertz(ゴンペルツ)分布に従う。

(ただし、それぞれパラメータは適切な範囲にあるとする。)

### 統計的推定

#### 十分統計量

統計学 p. 55

[Wiki](https://ja.wikipedia.org/wiki/%E5%8D%81%E5%88%86%E7%B5%B1%E8%A8%88%E9%87%8F)

確率変数 $X$ と統計量 $T(X)$ に対し、「$T(X)$ は $\theta$ に対して十分である」とは、$T(X)$ の値が条件付けられたとき、$X$ の従う条件付き確率分布が母数 $\theta$ に依存しないこと。すなわち、$\mathrm{Pr}(x\mid T(X)=t,\ \theta )=\mathrm{Pr}(x\mid T(X)=t)$ であること。

#### (フィッシャーの)因子分解定理

統計学 p. 57

[Wiki](https://ja.wikipedia.org/wiki/%E5%8D%81%E5%88%86%E7%B5%B1%E8%A8%88%E9%87%8F#%E3%83%95%E3%82%A3%E3%83%83%E3%82%B7%E3%83%A3%E3%83%BC%E3%81%AE%E5%9B%A0%E5%AD%90%E5%88%86%E8%A7%A3%E5%AE%9A%E7%90%86)

$X$ の確率密度関数(または確率質量関数)を $f(x; \theta)$ とする。$T(X)$ が十分統計量のときに限り、ある関数 $g,h$ が存在して、$f(x;\theta) = h(x)g(T(x);\theta)$ が成り立つ。

具体例: ベルヌーイ分布 $\mathrm{Bernoulli}(\theta)$ から $n$ 回サンプリングし、結果を $X=(x_1,\ldots,x_n)$ とする。$T(X)=\sum_{i=1}^n x_i$ とすると、
$$
\begin{align*}
f(X)&=\theta^{\sum_{i=1}^n x_i}(1-\theta)^{n-\sum_{i=1}^n x_i}\\
    &= (1) \cdot (\theta^{T(x)}(1-\theta)^{n-T(x)})\\
    &\eqqcolon h(X)g(T(X);\theta)
\end{align*}
$$
となって、$T(X)$ が十分統計量であることが確認できる。

#### ラオ・ブラックウェルの定理

統計学 p. 59

[Wiki: Mean-squared-error version](https://en.wikipedia.org/wiki/Rao%E2%80%93Blackwell_theorem#Mean-squared-error_version)

母数 $\theta$ の推定量を $\delta(X)$、十分統計量を $T(X)$ とし、

$$
\delta_1(X)=\mathbb{E}[\delta(X)\mid T(X)]
$$

をラオ・ブラックウェル推定量とする。

この推定量の平均二乗誤差は、元の推定量の平均二乗誤差以下となる:

$$
\mathbb{E}[(\delta_1(X)-\theta)^2] \leq \mathbb{E}[(\delta(X)-\theta)^2].
$$

#### モーメント法

統計学 p. 63

[Wiki](https://ja.wikipedia.org/wiki/%E4%B8%80%E8%88%AC%E5%8C%96%E3%83%A2%E3%83%BC%E3%83%A1%E3%83%B3%E3%83%88%E6%B3%95) (一般化モーメント法)

統計モデルのパラメータを推定する方法の1つ。

$m$ 個のパラメータ $\theta = (\theta_1,\ldots,\theta_m)$ を持つ確率分布 $f(x;\theta)$ が与えられたとき、$K$ 次までのモーメントを用いて、$\theta$ が次のように与えられたとする:

$$
\theta_j = g_j(\mu_1,\ldots,\mu_K),\quad j=1,\ldots,m.
$$

そして、各モーメントの推定量を求める:

$$
\begin{align*}
\hat{\mu}_1 = \frac{1}{n}\sum_{i=1}^{n}X_i,\\
\hat{\mu}_k = \frac{1}{n}\sum_{i=1}^{n}(X_i-\hat{\mu}_1)^k,\quad k=2,\ldots,K.
\end{align*}
$$

このとき、$\hat{\theta}_j = g_j(\hat{\mu}_1,\ldots,\hat{\mu}_K)$ が、パラメータ $\theta_j$ のモーメント法による推定量となる。

#### 不偏推定量

統計学 p. 67

$\hat{\theta}$ が母数 $\theta$ の不偏推定量:

$$
\mathbb{E}[\hat{\theta}]=\theta.
$$

#### 一致推定量

統計学 p. 68

$\hat{\theta}_n$ が母数 $\theta$ の一致推定量:

$$
\forall \epsilon>0, \quad \lim_{n\to\infty}\mathrm{Pr}(|\hat{\theta}_n-\theta|>\epsilon)=0.
$$

例えば、$\hat{\theta}_n$ が不偏推定量であり $\mathrm{Var}(\hat{\theta}_n)\to 0$ を満たすとき、チェビシェフの不等式から、次のように示せる:

$$
\mathrm{Pr}(|\hat{\theta}_n-\theta|>\epsilon)\leq \frac{\mathrm{Var}(\hat{\theta}_n)}{\epsilon^2}\to 0.
$$

#### クラメール・ラオの不等式

統計学 p. 68

[Wiki](https://ja.wikipedia.org/wiki/%E3%82%AF%E3%83%A9%E3%83%A1%E3%83%BC%E3%83%AB%E3%83%BB%E3%83%A9%E3%82%AA%E3%81%AE%E9%99%90%E7%95%8C)

母数 $\theta$ が1つで、$\hat\theta$ がその不偏推定量であるとき、[適切な条件](https://ja.wikipedia.org/wiki/%E3%82%AF%E3%83%A9%E3%83%A1%E3%83%BC%E3%83%AB%E3%83%BB%E3%83%A9%E3%82%AA%E3%81%AE%E9%99%90%E7%95%8C#%E6%AD%A3%E8%A6%8F%E6%80%A7%E3%81%AE%E6%9D%A1%E4%BB%B6)のもとで、以下が成立する:

$$
\text{Var}(\hat{\theta}) \geq \frac{1}{I(\theta)}.
$$

ただし、$I(\theta)$ はフィッシャー情報量で、スコア関数 $V(x;\theta)=\frac{\partial}{\partial \theta}\ln f(x;\theta)$ の分散 $\mathrm{Var}(V(x;\theta)) = \mathbb{E}[V(x;\theta)^2]$ で定義される(なお、スコア関数の期待値が0であることを用いた)。

より一般的な設定なども、Wikiなどでは扱われる。

#### 有効推定量

統計学 p. 69

不偏推定量 $\hat{\theta}$ が、クラメール・ラオの不等式の下限を達成するとき、$\hat{\theta}$ は $\theta$ の有効推定量と呼ばれる。

#### 効率

統計学 p. 69

不偏推定量 $\hat{\theta}$ について、クラメール・ラオの不等式より、

$$
\frac{I(\theta)^{-1}}{\mathrm{Var}(\hat{\theta})} \leq 1
$$

であるが、この左辺を $\hat{\theta}$ の効率と呼ぶ。1に近いほど、$\hat{\theta}$ は有効推定量に近い。

#### 漸近相対効率

2つの不偏推定量を $X_n,Y_n$ とする。$X_n$ の $Y_n$ に対する漸近相対効率は、

$$
\lim_{n\to\infty}\frac{\mathrm{Var}(Y_n)}{\mathrm{Var}(X_n)}.
$$

#### AIC

統計学 p. 70

[Wiki](https://en.wikipedia.org/wiki/Akaike_information_criterion)

Akaike Information Criterion。統計モデルの当てはまりの良さを評価する指標。

モデルの最大対数尤度を $\ln(\hat{L})$、モデルのパラメータの自由度を $k$ とすると、AIC は次の式で定義される:

$$
\mathrm{AIC} = - 2\ln(\hat{L}) + 2k
$$

これを最小化するモデルが、良いモデルとされる。

拡張や別種として、TIC(竹内情報量基準)、GIC(一般化情報量基準)、BIC(ベイズ情報量基準)、HQ(ハナン・クイン情報量基準)などがある。

#### 漸近正規性・漸近有効性

統計学 p.77

$X_1, \ldots, X_n$ が無作為抽出のとき、

$$
I_n(\theta) = n I_1(\theta)
$$

となる。ただし、$I_k(\theta)$ は、$k$ 個の無作為抽出に対するフィッシャー情報量。

そして、クラメール・ラオの不等式より、不偏推定量 $\hat{\theta}$ について、

$$
V_n[\hat{\theta}] \geq \frac{1}{I_n(\theta)} = \frac{1}{n I_1(\theta)}
$$

であるので、

$$
\mathbb{E}[(\sqrt{n}(\hat{\theta}-\theta))^2] = n V_n[\hat{\theta}] \geq \frac{1}{I_1(\theta)}
$$

となる。適当な正則条件のもとで、最尤推定量 $\hat{\theta}_n^\mathrm{ML}$ は、この下限を漸近的に実現し、最尤推定量の漸近正規性が示される:

$$
\sqrt{n}(\hat{\theta}_n^\mathrm{ML}-\theta) \xrightarrow{d} \mathcal{N}\left(0, \frac{1}{I_1(\theta)}\right).
$$

さらに、以下も成り立ち、最尤推定量の漸近有効性が示される:

$$
\lim_{n\to\infty}\mathbb{E}[(\sqrt{n}(\hat{\theta}_n^\mathrm{ML}-\theta))^2] = \frac{1}{I_1(\theta)}.
$$

#### デルタ法

統計学 p. 79

[Wiki](https://en.wikipedia.org/wiki/Delta_method)

確率変数の漸近分布を導出する方法の一つ。

$g(\theta)$ は真のパラメータ $\theta^*$ で微分可能で、$g'(\theta^*) \neq 0$ とする。このとき、
$$
\sqrt{n}(\hat{\theta}_n - \theta^*) \xrightarrow{d} \mathcal{N}(0, \sigma^2)
$$
ならば、
$$
\sqrt{n}(g(\hat{\theta}_n) - g(\theta^*)) \xrightarrow{d} \mathcal{N}(0, \sigma^2 (g'(\theta^*))^2)
$$
となる。

#### 正則条件

統計学 p.81 コラム

適当な正則条件と言った場合、一般に以下のような条件が満たされていることを指すことが多い:

(1) 確率密度関数が存在。
(2) 分布の台がパラメータによらない。
(3) 偏微分と積分が交換可能。
(4) スコア関数の適当な次数までのモーメントが存在。
(5) フィッシャー情報量が正、または、フィッシャー情報行列が正定値。

### 仮説検定

#### 検定の誤り

統計学 p. 89

帰無仮説を $H_0: \theta \in \Theta_0$、対立仮説を $H_1: \theta \in \Theta_1$ とする。

帰無仮説が正しいときに棄却してしまう: 第1種の過誤、確率を $\alpha$ とし危険率と呼ぶ。有意水準はその上限に等しい。

帰無仮説が誤りのときに棄却しない: 第2種の過誤、確率を $\beta$ とし検出力は $1-\beta$。

![検出力](https://bellcurve.jp/statistics/wp-content/uploads/2017/05/795316b92fc766b0181f6fef074f03fa-1.png)

#### 検出力

統計学 p. 90

まず、$\beta$ を第2種の過誤の確率、すなわち、対立仮説 $H_1$ が正しいときに誤って帰無仮説 $H_0$ を棄却しない確率と定義する。

このとき、検出力は $1-\beta$ で表される。帰無仮説 $H_0$ が正しくないときに、正しく帰無仮説 $H_0$ を棄却する確率となる。

例えば、片側検定だったら、有意水準(帰無仮説が正しいときに、帰無仮説を棄却する確率)は $\mathrm{Pr}(X\geq c\mid H_0)$ で表されるが、検出力は $\mathrm{Pr}(X\geq c\mid H_1)$ で表される。

#### 一様最強力検定

統計学 p. 92 (Wikiに合わせて記法を変えているので注意)

[Wiki](https://en.wikipedia.org/wiki/Uniformly_most_powerful_test)

有意水準 $\alpha$ の検定 $\phi$ が一様最強力検定であるとは、任意の有意水準 $\alpha$ 以下の検定 $\phi'$ よりも、検出力が大きいことを指す:

$$
1-\beta'(\theta) \leq 1-\beta(\theta) \quad \forall \theta \in \Theta_1.
$$

ただし、$\beta(\theta)$ と $\beta'(\theta)$ は、それぞれ検定 $\phi$ と $\phi'$ の第2種の過誤の確率。

#### ネイマン・ピアソンの補題

統計学 p. 93

2つの仮説 $H_0: \theta=\theta_0$ と $H_1: \theta=\theta_1$ の間で仮説検定を行う際に、$H_1$ を支持し $H_0$ を排除するような、次に示す尤度比による尤度比検定:

$$
\Lambda (x)={\frac {L(x\mid \theta_{0})}{L(x\mid \theta_{1})}}\leq k
$$

（ただしここで $\mathrm{Pr}(\Lambda (X)\leq k|H_{0})=\alpha$ とする）が、危険率 $\alpha$ の仮説検定の中で最も検出力 $1-\beta$ が大きい。

#### 不偏検定

統計学 p. 95 (ここで記法を戻しているので注意。ここの $\beta$ は先ほどまででいう $1-\beta$ である。文献などによってこの辺りはかなり揺れていそう。ちなみに、戻した理由は不偏検定の文脈では以下の方がよく見かけるから。)

有意水準 $\alpha$ の検定が不偏であるとは、その検出力関数 $\beta(\theta)$ が、

$$
\beta(\theta) \geq \alpha \quad \forall \theta \in \Theta_1
$$

を満たすことを指す。
つまり、間違った仮説のときの方が正しく棄却されやすい。

#### Z検定

統計学 p. 102

[Wiki](https://ja.wikipedia.org/wiki/Z%E6%A4%9C%E5%AE%9A)

基本的には、母集団が正規分布に従い、かつ標準偏差が $\sigma$ であるときに、標本から得た平均によって、母平均が $\mu$ かどうかを検定する。標本の平均が $x$ でサイズが $n$ のとき、
$$
z=\frac{x-\mu}{\mathrm{SE}} \quad \text{where} \quad \mathrm{SE}=\frac{\sigma}{\sqrt{n}}
$$
を計算し、有意かどうかを判断する。

#### t検定

統計学 p. 104

[Wiki](https://ja.wikipedia.org/wiki/T%E6%A4%9C%E5%AE%9A)

自由度 $n-1$ の[t分布](https://ja.wikipedia.org/wiki/T%E5%88%86%E5%B8%83)とは、$X_1, \ldots, X_n$ を平均 $\mu$、分散 $\sigma^2$ の正規分布に従う独立な確率変数、標本平均 $\bar{X}=\frac{1}{n}\sum_{i=1}^{n}X_i$、不偏分散を $S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar{X})^2$ としたときに
$$
t=\frac{\bar{X}-\mu}{S/\sqrt{n}}
$$
が従う分布のこと。

母集団が正規分布に従うときに、得られた標本の平均から推定される母集団の平均が $\mu$ と有意に異なるかどうかを検定する。

以下は[t検定のWiki](https://ja.wikipedia.org/wiki/T%E6%A4%9C%E5%AE%9A)からの引用。

> 1900年ごろのビールは、酵母の数が正確に計測できなかったために、味が不安定だったと言われる。 発酵タンクの数はとても少なかった（小標本であった）にもかかわらず、正規分布をつかって推定していたため、精度が悪かった。 ゴセットはそれまでのデータを調べ上げ、平均からの偏差を不偏標準誤差で割った単純な値（t値）が、確率分布（t分布）に従うことを発見した。

この逸話を憶えておくと、t検定が小標本のときにも有効である理由が思い出しやすい。

#### F検定

[Wiki](https://ja.wikipedia.org/wiki/F%E6%A4%9C%E5%AE%9A)

自由度 $d_1,d_2$ の[F分布](https://ja.wikipedia.org/wiki/F%E5%88%86%E5%B8%83)とは、カイ二乗分布に従う2つの確率変数 $U_1 \sim \chi^2_{d_1}$, $U_2 \sim \chi^2_{d_2}$ が独立であるとき、統計量
$$
F = \frac{U_1/d_1}{U_2/d_2}
$$
が従う分布のこと。

独立な2つの正規母集団からの標本について、母分散が等しいという帰無仮説のもとで、不偏分散の比 $S_1^2/S_2^2$ は自由度 $(n_1-1,n_2-1)$ のF分布に従うので、2つの母集団の分散や標準偏差が等しいかどうかを検定するのに使われる。

#### カイ二乗検定

統計学 p. 105

[Wiki](https://en.wikipedia.org/wiki/Chi-squared_test)

自由度 $k$ の[カイ二乗分布](https://ja.wikipedia.org/wiki/%E3%82%AB%E3%82%A4%E4%BA%8C%E4%B9%97%E5%88%86%E5%B8%83)とは、$k$ 個の確率変数 $X_1, \ldots, X_k$ が独立で、それぞれ標準正規分布に従うとき、統計量 $Z=\sum_{i=1}^{k}{X_{i}}^{2}$ が従う分布のこと。

カイ二乗検定にはいくつか種類があるが、以下の設定で記述される[ピアソンのカイ二乗検定](https://en.wikipedia.org/wiki/Pearson's_chi-squared_test)がよく知られ、観測された頻度分布が期待される理論的な頻度分布と一致するかを検定する。

ある母集団から抽出された無作為標本に含まれる $n$ 個の観測値が、互いに排反な $k$ 個のカテゴリーに分類されるとする。第 $i$ カテゴリー（$i=1,2,\ldots,k$）に属する観測値の個数を $x_i$ とし、帰無仮説によって、1つの観測値が第 $i$ カテゴリーに属する確率 $p_i$ が与えられているとする。

このとき、各カテゴリーの期待度数 $m_i$ は $m_i=np_i$ で与えられ、次の関係が成り立つ。

$$
\sum_{i=1}^{k}p_i=1,\quad \sum_{i=1}^{k}m_i=n
$$

このとき、$n\to\infty$ の極限において、統計量 $\chi^2$ は自由度 $k-1$ のカイ二乗分布に従う:

$$
\chi^2=\sum_{i=1}^{k}\frac{(x_i-m_i)^2}{m_i}
$$

これは中心極限定理を基にすると理解しやすい。
各 $i$ において、中心極限定理より、$\frac{x_i-n p_i}{\sqrt{n p_i(1-p_i)}}$ は標準正規分布 $\mathcal{N}(0,1)$ に $n\to \infty$ で分布収束する。
したがって、$\frac{x_i-n p_i}{\sqrt{n p_i}}$ は標準でない正規分布 $\mathcal{N}(0,1-p_i)$ に分布収束する。
ここから、$\sum_{i=1}^{k}x_i=n$ という制約により自由度が一個落ちる形にはなるが、多変量中心極限定理と適切な変換によって、上記で定めた $\chi^2$ が $k-1$ 個の独立な標準正規分布に従う確率変数の二乗和として表せ、結果として自由度 $k-1$ のカイ二乗分布に分布収束することが示される。

参考文献は[A First Course in Mathematical Statistics](https://pi.math.cornell.edu/~web472/spring04/stat04.pdf)など多数

### 主なデータ解析手法

#### 平均への回帰

統計学 p. 132 コラム

[Wiki](https://ja.wikipedia.org/wiki/%E5%B9%B3%E5%9D%87%E3%81%B8%E3%81%AE%E5%9B%9E%E5%B8%B0)

平均と乖離した標本が得られた確率変数について、再度標本を得ると最初より平均に近づく傾向があるという現象。

$X$ と $Y$ は同じ平均 $\mu$、分散 $\sigma^2$ の多変量正規分布に従うとし、両者の相関係数を $-1<\rho<1$ とする。
正規分布の性質から(普通に計算すれば出てくるが、まぁまぁ面倒)、

$$
\mathbb{E}[Y\mid X=x] = \mu + \rho(x-\mu), \quad \mathrm{Var}[Y\mid X=x] = \sigma^2(1-\rho^2)
$$

となる。

ここで、$x \neq \mu$ のとき、
$$
\left| \mathbb{E}[Y\mid X=x] - \mu \right| = |\rho||x-\mu| < |x-\mu|
$$
であるので、「$X=x$ を観測したという条件付きでの $Y$ の期待値」は、「元の $x$」よりも平均 $\mu$ に近いことがわかる。他の分布でも、平均への回帰は起こる。

#### マクネマー検定

統計学 p. 136

[統計WEB](https://bellcurve.jp/statistics/glossary/588.html)

対応のある二値型のデータを用い、2つの処理の結果に差があるかを検定する。
2行2列のクロス集計表の各セルの度数を、次のように $a,b,c,d$ とする。

| 条件1 / 条件2 | $y_1$ | $y_2$ |
| --- | --- | --- |
| $x_1$ | $a$ | $b$ |
| $x_2$ | $c$ | $d$ |

Yatesの連続補正を含む検定統計量は、次の式で求められる。

$$
\chi_0^2=\frac{(|b-c|-1)^2}{b+c}.
$$

#### ウィルコクソン順位和検定

統計学 p. 142

[統計WEB](https://bellcurve.jp/statistics/course/26101.html)

対応のない2標本の差を調べるノンパラメトリック検定。
比較する2標本の全データに順位を付け、標本ごとに順位を合計して検定する。
[マンホイットニーU検定と同じ結論が得られる](https://bellcurve.jp/statistics/course/26258.html)。

#### ウィルコクソン符号付き順位検定

統計学 p. 143

[統計WEB](https://bellcurve.jp/statistics/course/26159.html)

対応のある2標本の差を調べるノンパラメトリック検定。
各対の差を求め、差が0の対を除き、差の絶対値が小さい順に順位を付ける。
正の差と負の差についてそれぞれ順位の合計を求め、その小さい方を検定統計量とする。

## 統計応用

### 統計応用共通手法

#### 標本数

統計学 p.159 コラム

[神戸大学](https://www2.kobe-u.ac.jp/~hamori/Jhamori/explanation(sample%20size).pdf)

[統計WEB](https://bellcurve.jp/statistics/glossary/1879.html)

よくある用語の誤用に注意。

母集団から無作為に20個のデータを含む標本を取り出す操作を30回繰り返した。

標本の大きさ (sample size): 20
標本数 (number of samples): 30

「標本」という用語が、「分析を行う個体の集合」を意味することを理解すると、誤解を防げるのかも。

#### 母数

統計学 p.159 コラム

[Wiki](https://ja.wikipedia.org/wiki/%E6%AF%8D%E6%95%B0)

よくある用語の誤用に注意。

確率変数の確率分布を特徴付ける数。例えば、正規分布の母数は、平均 $\mu$ および分散 $\sigma^2$ となる。

全体の数や分母といった意味ではないので、区別すること。

#### Fisherの三原則

統計学 p. 159

[統計WEB](https://bellcurve.jp/statistics/course/12744.html)

「反復」「無作為化」「局所管理」

乱塊法は、Fisherの三原則を満たす。

#### 乱塊法

統計学 p. 161

[統計WEB](https://bellcurve.jp/statistics/glossary/5613.html)

実験計画の用語。実験全体を無作為化しない。代わりに、局所管理の考えに基づいてブロック因子を導入し、ブロック内でのみ無作為化を行う。

#### ミンコフスキー距離

統計学 p. 183

[Wiki](https://ja.wikipedia.org/wiki/ミンコフスキー距離#定義)

$p\geq1$ とし、2点 $X=(x_1,\ldots,x_n)$、$Y=(y_1,\ldots,y_n)$ の距離を、

$$
D(X,Y)=\left(\sum_{i=1}^n|x_i-y_i|^p\right)^{1/p}
$$

と定義する。$p=1$ はマンハッタン距離、$p=2$ はユークリッド距離に対応する。

#### ウォード法

統計学 p. 183

[SciPy公式: linkage](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html)

階層的クラスター分析の一種。

#### 最遠距離法

統計学 p. 183 (最近距離法のみ)

[SciPy公式: linkage](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html)

2群それぞれの群に属する点の間の距離の最大値で定める。

$$
d(u,v)=\max_{i,j}\operatorname{dist}(u[i],v[j]).
$$

ここで、$u[i]$、$v[j]$ は各群に属する点を表す。
各段階で群間距離が最小の2群を併合し、距離を更新する。

### 人文科学分野キーワード

#### テストの信頼性

統計学 p.207,208

テストの信頼性とは、測定値が一貫している度合いを表す概念。
テストの妥当性とは、テストが本来目的とする内容を実際に測定できている度合いを表す概念。

#### 本質的タウ等価測定

統計学 p. 208

[Wiki](https://ja.wikipedia.org/wiki/クロンバックのα係数#歴史)

比較するテストや尺度の真値が、測定対象者によらない定数だけ異なる測定をいう。

#### クロンバックのアルファ係数

統計学 p. 208

[Wiki](https://ja.wikipedia.org/wiki/クロンバックのα係数#式と計算)

テストや尺度の内的整合性を測る指標であり、次の式で計算される。

$$
\alpha = \frac{k}{k-1} \left(1-\frac{\sum_{i=1}^k \sigma_{y_i}^2}{\sigma_y^2}\right).
$$

ここで、$k$ は項目数、$\sigma_{y_i}^2$ は各項目の分散、
$\sigma_y^2$ は合計スコア $y=\sum_{i=1}^k y_i$ の分散である。

### 社会科学分野キーワード

#### AR(2)モデル

統計学 p. 224

[Wiki](https://ja.wikipedia.org/wiki/%E8%87%AA%E5%B7%B1%E5%9B%9E%E5%B8%B0%E3%83%A2%E3%83%87%E3%83%AB)

Autoregressive model of order 2。自己回帰モデル。

$$
x_t = \phi_1 x_{t-1} + \phi_2 x_{t-2} + \epsilon_t
$$

#### 弱定常

統計学 p. 224 (定常のみ)

[Wiki](https://ja.wikipedia.org/wiki/%E5%AE%9A%E5%B8%B8%E9%81%8E%E7%A8%8B)

弱定常: 平均と分散が時刻に依存しない。正確には、有限の二次モーメントを持ち、平均が時刻に依存せず、自己共分散が時間差のみに依存するという条件で定義付けられる。

一見すると、平均が時刻に依存しない訳がないと思うが、このようなモデルでは、過去に無限に遡れると暗黙に仮定している。

また、例えばAR(2)モデルでは、特性方程式
$$
1-\phi_1z-\phi_2z^2=0
$$
のすべての根が $|z|>1$ を満たすかどうかで、弱定常かどうかを判定することがある(より正確な主張などは、[こちらのPDF](https://www.stat.berkeley.edu/~bartlett/courses/153-fall2010/lectures/6.pdf)などを参照されたい)。

なお、通常の定常は、確率分布が時間や位置によって変化しないことを意味する。

#### 自己相関係数

統計学 p. 224 (過去問の方が主な出典)

$$
\rho_k = \frac{\mathrm{Cov}(x_t,x_{t-k})}{\sqrt{\mathrm{Var}(x_t)\mathrm{Var}(x_{t-k})}}
$$

where

$$
\mathrm{Cov}(x_t,x_{t-k}) = \mathbb{E}[(x_t-\mathbb{E}[x_t])(x_{t-k}-\mathbb{E}[x_{t-k}])]
$$

#### ユール・ウォーカー推定量

統計学 p. 224 (過去問の方が主な出典)

[Yule--Walker法](https://www.mi.u-tokyo.ac.jp/mds-oudan/lecture_document_2019_math7/%E6%99%82%E7%B3%BB%E5%88%97%E8%A7%A3%E6%9E%90%EF%BC%88%EF%BC%96%EF%BC%89_2019.pdf)で求められる推定量

自己相関とAR係数に関する連立方程式を解いて求まる。

### その他

主に過去問を解いていて、気になった話などです。

#### 独立性と累積分布関数

変数 $X,Y$ が独立であることと、累積分布関数 $F(x,y)$ が $F_X(x)F_Y(y)$ と各変数ごとの累積分布関数の積で表されることは同値である。

$\implies$ は独立性の定義などをボレル集合によって明確にした上であれば自明。

$\impliedby$ は、任意の $a<b$,$c<d$ に対して、
$$
\begin{align*}
    \mathrm{Pr}(a<X\leq b,\ c<Y\leq d) &= F(b,d)-F(a,d)-F(b,c)+F(a,c)\\
    &= F_X(b)F_Y(d)-F_X(a)F_Y(d)-F_X(b)F_Y(c)+F_X(a)F_Y(c)\\
    &= (F_X(b)-F_X(a))(F_Y(d)-F_Y(c))\\
    &= \mathrm{Pr}(a<X\leq b)\mathrm{Pr}(c<Y\leq d)
\end{align*}
$$
となる。
そして、半開区間からなる集合族は $\pi$ システム(共通部分に関して閉じている部分集合族)であり、[$\pi-\lambda$ 定理](https://mathlandscape.com/dynkin-system/#toc5)から、任意のボレル集合 $A,B$ に対して拡張されて、一般に等式が従う。

#### 条件付き期待値・分散

[高校数学の美しい物語](https://manabitimes.jp/math/1062)

1. $\mathbb{E}_X[X] = \mathbb{E}_Y[\mathbb{E}_X[X\mid Y]]$
2. $\mathrm{Var}_X[X] = \mathbb{E}_Y[\mathrm{Var}_X[X\mid Y]] + \mathrm{Var}_Y[\mathbb{E}_X[X\mid Y]]$

「$X$ の分散 = $X\mid Y$ の分散の期待値 + $X\mid Y$ の期待値の分散」

$$
\begin{align*}
    \mathrm{Var}_X[X] &= \mathbb{E}_X[X^2]-\mathbb{E}_X[X]^2 && (\text{分散の公式})\\
    &= \mathbb{E}_Y[\mathbb{E}_X[X^2\mid Y]]-\mathbb{E}_Y[\mathbb{E}_X[X\mid Y]]^2 && (\text{条件付き期待値の公式})\\
    &= \mathbb{E}_Y[\mathrm{Var}_X[X\mid Y]+\mathbb{E}_X[X\mid Y]^2]-\mathbb{E}_Y[\mathbb{E}_X[X\mid Y]]^2 &&(\text{分散の公式})\\
    &= \mathbb{E}_Y[\mathrm{Var}_X[X\mid Y]] +\mathbb{E}_Y[\mathbb{E}_X[X\mid Y]^2] -\mathbb{E}_Y[\mathbb{E}_X[X\mid Y]]^2&& (\text{期待値の線形性})\\
    &= \mathbb{E}_Y[\mathrm{Var}_X[X\mid Y]] +\mathrm{Var}_Y[\mathbb{E}_X[X\mid Y]] && (\text{分散の公式})
\end{align*}
$$

#### チェビシェフの不等式

[Wiki](https://ja.wikipedia.org/wiki/%E3%83%81%E3%82%A7%E3%83%93%E3%82%B7%E3%82%A7%E3%83%95%E3%81%AE%E4%B8%8D%E7%AD%89%E5%BC%8F)

$k>0$、$0<\sigma^2=\mathrm{Var}(X)<\infty$ のとき、次が成立する:

$$
\mathrm{Pr}(|X-\mathbb{E}[X]|\geq k\sigma)\leq \frac{1}{k^2}.
$$

#### 経験分布関数

$X_1,\ldots,X_n$ を独立同分布に従う確率変数とする。このとき、経験分布関数は次のように定義される:
$$
\mathbb{F}_n(x) \coloneqq \frac{1}{n}\sum_{i=1}^n \mathbf{1}_{\{X_i \leq x\}}
$$

つまり、グラフにすると、横軸が得られた値、縦軸がその値以下のデータの割合を表す階段状の関数となる。

#### モンティ・ホール問題

一般的なモンティ・ホールの設定は既知とし、プレイヤーが扉1を選び、司会者が扉3を開けてハズレを示した場合を考える。

もし、扉3がハズレなら司会者が必ずそれを開けるルールなら、扉1,2のアタリの条件付き確率は各 $\frac{1}{2}$ なので、扉を変える利点はない。

一方、通常のルールでは、扉1にアタリがある場合に、扉2と扉3のどちらかを等確率で「ランダムに」開けるという、追加の確率的な操作が加わる。勿論、この二択に扉1は含まれていない。
このような非対称性が、司会者が扉3を開けてハズレを示したという条件付きでの、扉1 or 2にアタリがある確率に偏りを生じさせる。

これを理解すると、世間一般にいうモンティ・ホール問題の非自明性は、問題文が設定を曖昧にしていることに起因していそう、という感想になりますね。
