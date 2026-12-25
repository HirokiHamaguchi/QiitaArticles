# 最適化関連の個人的用語集

この記事は、最適化関連の用語のうち、個人的に気になったものをまとめたものです。

私が飽きるまでは更新される可能性があります。

## 目次

<!-- INDEX -->

- [最適化関連の個人的用語集](#最適化関連の個人的用語集)
  - [目次](#目次)
  - [引用について](#引用について)
  - [用語集](#用語集)
    - [(L0, L1) Smoothness](#l0-l1-smoothness)
    - [Additive Smoothing](#additive-smoothing)
    - [AGD Without Descent](#agd-without-descent)
    - [Alexandrov Theorem](#alexandrov-theorem)
    - [Antithetic Variates](#antithetic-variates)
    - [Asplund Space](#asplund-space)
    - [Augmented Lagrangian Method](#augmented-lagrangian-method)
    - [Basic Linear Algebra Subprograms](#basic-linear-algebra-subprograms)
    - [Bayesian Network](#bayesian-network)
    - [Bellman Equation](#bellman-equation)
    - [Bilevel Optimization](#bilevel-optimization)
    - [Blaschke’s Inclusion Theorem](#blaschkes-inclusion-theorem)
    - [Carathéodory's Extension Theorem](#carathéodorys-extension-theorem)
    - [Carathéodory's Theorem (Convex Hull)](#carathéodorys-theorem-convex-hull)
    - [Cesàro Summation](#cesàro-summation)
    - [Cheeger Constant](#cheeger-constant)
    - [Clarke Regularity](#clarke-regularity)
    - [Competitive Ratio](#competitive-ratio)
    - [Composite Optimization](#composite-optimization)
    - [Copositive Matrix](#copositive-matrix)
    - [Cosmic Closure](#cosmic-closure)
    - [Cyclical Monotonicity](#cyclical-monotonicity)
    - [Danskin's Theorem](#danskins-theorem)
    - [Decision-Focused Learning](#decision-focused-learning)
    - [Differential Privacy](#differential-privacy)
    - [Dini Derivative](#dini-derivative)
    - [Eckart–Young–Mirsky Theorem](#eckartyoungmirsky-theorem)
    - [Ekeland's Variational Principle](#ekelands-variational-principle)
    - [Epi-Convergence](#epi-convergence)
    - [Euclidean Bottleneck Steiner Tree Problem](#euclidean-bottleneck-steiner-tree-problem)
    - [Exponential Time Hypothesis](#exponential-time-hypothesis)
    - [Factored Gradient Descent](#factored-gradient-descent)
    - [Feasibility Jump](#feasibility-jump)
    - [Fine-Grained Complexity](#fine-grained-complexity)
    - [Fixed Point](#fixed-point)
    - [Fixed-Parameter Tractability](#fixed-parameter-tractability)
    - [Frank–Wolfe Theorem](#frankwolfe-theorem)
    - [Fredholm Alternative](#fredholm-alternative)
    - [Fully Composite](#fully-composite)
    - [Generalized Cauchy Point](#generalized-cauchy-point)
    - [Generalized Gradient](#generalized-gradient)
    - [Generalized Jacobian](#generalized-jacobian)
    - [Generalized Moment Problem](#generalized-moment-problem)
    - [Gradient Checkpointing](#gradient-checkpointing)
    - [Graphical Lasso](#graphical-lasso)
    - [Growth Condition](#growth-condition)
    - [Hadamard Manifold](#hadamard-manifold)
    - [Hausdorff Distance](#hausdorff-distance)
    - [Heavy-Ball Method](#heavy-ball-method)
    - [Hilbert Space](#hilbert-space)
    - [Hoffman–Pereira Matrix](#hoffmanpereira-matrix)
    - [Hopf–Rinow Theorem](#hopfrinow-theorem)
    - [Inner and Outer Semicontinuity](#inner-and-outer-semicontinuity)
    - [Inverse Problem](#inverse-problem)
    - [Invex Function](#invex-function)
    - [Itoh–Abe Method](#itohabe-method)
    - [John Ellipsoid](#john-ellipsoid)
    - [KL Property](#kl-property)
    - [Landau–Kolmogorov Inequality](#landaukolmogorov-inequality)
    - [Linear Minimization Oracle](#linear-minimization-oracle)
    - [Locus](#locus)
    - [Luo–Tseng Error Bound](#luotseng-error-bound)
    - [Markov Decision Process](#markov-decision-process)
    - [Master Equation](#master-equation)
    - [Maximum Theorem](#maximum-theorem)
    - [Minimax Theorem](#minimax-theorem)
    - [Minkowski Functional](#minkowski-functional)
    - [Minkowski–Weyl Theorem](#minkowskiweyl-theorem)
    - [Mixed Integer Programming](#mixed-integer-programming)
    - [Morse Theory](#morse-theory)
    - [Motzkin's Transposition Theorem](#motzkins-transposition-theorem)
    - [Motzkin–Straus Formulation](#motzkinstraus-formulation)
    - [Moving Balls Approximation](#moving-balls-approximation)
    - [Nash Equilibrium Problem](#nash-equilibrium-problem)
    - [Newton–Schulz](#newtonschulz)
    - [Neyman–Pearson Classification](#neymanpearson-classification)
    - [Optimal Transport](#optimal-transport)
    - [Ordinal Regression](#ordinal-regression)
    - [Osgood's Example](#osgoods-example)
    - [Polyak Inequality](#polyak-inequality)
    - [Prioritized Constraints](#prioritized-constraints)
    - [Proximal Gradient](#proximal-gradient)
    - [Proximal Point Algorithm](#proximal-point-algorithm)
    - [Prune and Search](#prune-and-search)
    - [PTAS](#ptas)
    - [Quasar Convexity](#quasar-convexity)
    - [Quasiconvex](#quasiconvex)
    - [R-Convergence](#r-convergence)
    - [Rademacher Complexity](#rademacher-complexity)
    - [Rademacher's Theorem](#rademachers-theorem)
    - [Radon's Theorem](#radons-theorem)
    - [Radon–Nikodym Derivative](#radonnikodym-derivative)
    - [ResNet](#resnet)
    - [Rockafellar's Cyclic Monotonicity Theorem](#rockafellars-cyclic-monotonicity-theorem)
    - [Saddle-Point Problem](#saddle-point-problem)
    - [Satisfiability Modulo Theories](#satisfiability-modulo-theories)
    - [Semismooth Newton Method](#semismooth-newton-method)
    - [Semismoothness](#semismoothness)
    - [Set-Valued Function](#set-valued-function)
    - [Sinkhorn–Knopp Algorithm](#sinkhornknopp-algorithm)
    - [Star Convexity](#star-convexity)
    - [Streaming Algorithm](#streaming-algorithm)
    - [Sturm's Theorem](#sturms-theorem)
    - [Submodular Function](#submodular-function)
    - [Ursescu Theorem](#ursescu-theorem)
    - [Variational Inequality](#variational-inequality)
    - [VC Dimension](#vc-dimension)
    - [Wasserstein DRO](#wasserstein-dro)
    - [Weber Problem](#weber-problem)
    - [Łojasiewicz Inequality](#łojasiewicz-inequality)
  - [最後に](#最後に)

## 引用について

この記事では、自分の知らない用語をまとめるという性質上、非常に多数の引用・スクショが登場します。非営利目的ではあるものの、著作権の侵害にあたる行為をすることは私の本意ではありませんので、その運用ルールを示しておきます。

まず、Wikipediaに関しては、文章は[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)のライセンスで公開されているため、[引用元を明示するなどして](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)引用可能です。また、各画像についても、それぞれのライセンスを確認したうえで、適切な引用を行っています。

一方で、arXivの論文やジャーナルの論文などは、一般には転載を禁じていることが多いです。属地主義の原則に基づき、日本の著作権法において引用として認められる範囲の利用かどうかが適法性の焦点になると理解しています([出典1](https://www.bunka.go.jp/seisaku/chosakuken/seidokaisetsu/chosakukensha_fumei/index.html) [出典2](https://utelecon.adm.u-tokyo.ac.jp/articles/copyright/basic/) [出典3](https://www.bunka.go.jp/seisaku/chosakuken/seidokaisetsu/seminar/2024/pdf/94088901_01.pdf))。

特に、今回の場合、唯一怪しい点としては、引用と私のコメントにいわゆる主従関係があるかどうかという点です。この点に関しては、最低限の引用で済ませたり、自分の言葉による解説を多く入れたり、実験などを手元で再現して画像を載せたり、その他の情報を追加したりすることで、引用の範囲を超えないように注意しています。

## 用語集

<!-- WORDS -->

### (L0, L1) Smoothness

文献:

https://www.researchgate.net/profile/Mohammad-Alkousa-2/publication/413568957_First-Order_Methods_for_Optimization_Problems_with_Generalized_Smoothness_and_Generalized_Inexact_Oracle/links/6a8c89c7db725f1be9602a92/First-Order-Methods-for-Optimization-Problems-with-Generalized-Smoothness-and-Generalized-Inexact-Oracle.pdf

(First-Order Methods for Optimization Problems with Generalized Smoothness and Generalized Inexact Oracle. これの[11]が以下の論文)
<br>

https://arxiv.org/abs/1905.11881

(Zhang, J., He, T., Sra, S. and Jadbabaie, A., Why Gradient Clipping Accelerates Training: A Theoretical Justification for Adaptivity, arXiv:1905.11881, 2019.)

<!-- ![L0L1Smoothness_WHY-GRADIENT-CLIPPING-ACCELERATES-TRAINING](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/L0L1Smoothness/WHY-GRADIENT-CLIPPING-ACCELERATES-TRAINING.png) -->

> Definition 1. A second order differentiable function $f$ is $(L_0,L_1)$-smooth if $\|\nabla^2 f(x)\| \le L_0 + L_1 \|\nabla f(x)\|$.

![L0L1Smoothness_WHY-GRADIENT-CLIPPING-ACCELERATES-TRAINING-Fig1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/L0L1Smoothness/WHY-GRADIENT-CLIPPING-ACCELERATES-TRAINING-Fig1.png)

解説:

$L$-Smoothnessの一般化。

上記のFig.1にあるように、いくつかの問題設定において、勾配ノルムとSmoothnessに相関があることを契機として導入されたようである。

確かに、$L$-Smoothnessの仮定は現実的な問題と不整合だとはよく感じるので、非常に妥当で面白い。

### Additive Smoothing

文献:

https://en.wikipedia.org/wiki/Additive_smoothing

![AdditiveSmoothing_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AdditiveSmoothing/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Additive_smoothing>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

Additive SmoothingはLaplace Smoothingとも呼ばれている。少しだけ値を足してから頻度を求める。
なお、[Laplacian Smoothing](https://en.wikipedia.org/wiki/Laplacian_smoothing) もあるが、そちらはグラフ理論関連の話。

### AGD Without Descent

文献:

https://arxiv.org/abs/1910.09529

(Malitsky, Y. and Mishchenko, K., Adaptive Gradient Descent without Descent, arXiv:1910.09529v2, 2020.)

![AGDWithoutDescent_AGD-without-Descent](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AGDWithoutDescent/AGD-without-Descent.png)

解説:

適切な仮定の下、勾配の大域的な Lipschitz 定数が未知でも収束する適応的勾配降下法を提案した論文。
局所的な曲率を推定し、ステップサイズを自動的に調整し、各反復で目的関数値が単調減少するとは限らないことが特徴。
実際、上記アルゴリズムの4行目右側に注目すると、L-smoothの定義式に基づく、直接的な推定になっているのが読み取れる。

証明の中心は Lyapunov 型のエネルギー不等式であり、目的関数値の単調減少に依存せずに収束性を保証する。

### Alexandrov Theorem

文献:

https://en.wikipedia.org/wiki/Alexandrov_theorem

![AlexandrovTheorem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AlexandrovTheorem/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Alexandrov_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://people.math.sc.edu/howard/Notes/alex.pdf

(Howard, R., Alexandrov's Theorem on the Second Derivatives of Convex Functions via Rademacher's Theorem on the First Derivatives of Lipschitz Functions, University of South Carolina. p.19に主張、p.20から証明)

解説:

$U\subseteq\mathbb R^n$ を開凸集合とする。関数 $f\colon U\to\mathbb R$ が凸であるとき、$U$ の殆ど至る点で2階微分が存在する。

なお、[Rademacher's Theorem](#rademachers-theorem)に密接に関係する。

[上記文献](https://people.math.sc.edu/howard/Notes/alex.pdf)に基づく略証だけ記す。$\nabla f(x)$ を $\partial f(x)$ に置き換えたうえで、まず、

$$
F(x) \coloneqq x+\partial f(x),\qquad
G(y) \coloneqq \{x\in U\mid y\in F(x)\}
$$

とおく。この逆写像 $G$ は $F(U)$ 上で一価 (つまり、$G(y)$ が単集合) かつ1-Lipschitz連続である。Rademacherの定理より $G$ は殆ど至る所で微分可能であり、Sard Type Theoremと呼ばれる結果などを用いると

$$
(\partial f)'(x)=F'(x)-I=G'(y)^{-1}-I
$$

を得る。

### Antithetic Variates

文献:

https://en.wikipedia.org/wiki/Antithetic_variates

![AntitheticVariates_Wiki-Underlying-principle](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AntitheticVariates/Wiki-Underlying-principle.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Antithetic_variates>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![AntitheticVariates_Wiki-Example2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AntitheticVariates/Wiki-Example2.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Antithetic_variates>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

[負相関変量法・対称変量法](https://triadsou.hatenablog.com/entry/20100819/1282192611)とも呼ばれている。
モンテカルロ推定量の不偏性を保ちながら分散を小さくする。

### Asplund Space

文献:

https://arxiv.org/abs/2608.26328

(Mao, W. and Ye, J. J., Directional Optimality Conditions for Optimization Problems in Asplund Spaces, arXiv:2608.26328, 2026.)
<br>

https://en.wikipedia.org/wiki/Asplund_space

![AsplundSpace_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AsplundSpace/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Asplund_space>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

めちゃくちゃ大雑把に言えば、連続凸関数のフレシェ微分可能性について一定の保証を与えるBanach空間。

### Augmented Lagrangian Method

文献:

https://en.wikipedia.org/wiki/Augmented_Lagrangian_method

![AugmentedLagrangianMethod_Wiki-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AugmentedLagrangianMethod/Wiki-1.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Augmented_Lagrangian_method>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![AugmentedLagrangianMethod_Wiki-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AugmentedLagrangianMethod/Wiki-2.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Augmented_Lagrangian_method>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

拡張ラグランジュ関数法とも。ADMMはこの亜種。

### Basic Linear Algebra Subprograms

文献:

https://ja.wikipedia.org/wiki/Basic_Linear_Algebra_Subprograms

![BasicLinearAlgebraSubprograms_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/BasicLinearAlgebraSubprograms/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/Basic_Linear_Algebra_Subprograms>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

BLASという略語の方が有名。あくまでAPIであって、実装までを定めたものではないことに注意が必要。OpenBLASが具体的な実装例。

### Bayesian Network

文献:

https://ja.wikipedia.org/wiki/%E3%83%99%E3%82%A4%E3%82%B8%E3%82%A2%E3%83%B3%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF

![BayesianNetwork_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/BayesianNetwork/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%99%E3%82%A4%E3%82%B8%E3%82%A2%E3%83%B3%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

[Graphical Model](https://en.wikipedia.org/wiki/Graphical_model)の特殊ケースとしてBayesian Networkが存在する。

### Bellman Equation

文献:

https://ja.wikipedia.org/wiki/%E3%83%99%E3%83%AB%E3%83%9E%E3%83%B3%E6%96%B9%E7%A8%8B%E5%BC%8F

![BellmanEquation_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/BellmanEquation/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%99%E3%83%AB%E3%83%9E%E3%83%B3%E6%96%B9%E7%A8%8B%E5%BC%8F>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

動的計画法に関する最適性の必要条件を表す方程式。競プロ文脈との主要な違いは、$\beta$ が 1 未満であること。将来の価値を割り引くことで、有限時間での最適化を行うためである。

現在の状態で得られる最大の価値 =「今得られる報酬」+「割り引いた将来の価値」が最大になるように行動を選んだ結果。

| 記号 | 意味 |
| --- | --- |
| $V(x)$ | 状態 $x$ における最適な将来価値(価値関数) |
| $\Gamma(x)$ | 状態 $x$ で選択可能な行動 $a$ の集合 |
| $F(x,a)$ | 状態 $x$ で行動 $a$ を取った際の即時報酬 |
| $\beta$ | 将来価値の割引係数($0<\beta<1$) |
| $V(T(x,a))$ | 次の状態 $T(x,a)$ における最適な将来価値 (再帰的定義) |

### Bilevel Optimization

文献:

https://en.wikipedia.org/wiki/Bilevel_optimization

https://link.springer.com/book/10.1007/978-1-4757-2836-1

(Bard, J. F., Practical Bilevel Optimization: Algorithms and Applications, Springer, 1998.)

![BilevelOptimization_Practical-Bilevel-Optimization-Algorithms-and-Applications](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/BilevelOptimization/Practical-Bilevel-Optimization-Algorithms-and-Applications.png)

https://qiita.com/wilier/items/02c1d555fb8f0cb49840

(生物学関連の応用例。「細胞成長を目的関数としたときの最適なフラックス分布」を求めているよう。)

解説:

日本語では[2段階最適化](https://aip.riken.jp/uploads/fecafa5af37d3bb3c72bb9f4c133bc89.pdf)や[2段階計画](https://www.ism.ac.jp/~mirai/opta/seminar01.html)、[2レベル計画](https://orsj.org/wp-content/or-archives50/pdf/a_s/1998_156.pdf)と呼ばれているようである。

上記画像のように、上位問題が $x$ を選び、その $x$ に対する下位問題の最適解が $y$ でなければならない。 argminで書かれることもある。

例えばハイパーパラメータ選択では、下位で訓練データに対する損失を最小化するモデルパラメータを選択し、上位で検証データに対する損失を最小化するハイパーパラメータを選択する、などの用例がある。

(一見すると検証データで最適化するなんてダメでは? と思うが、通常のグリッドサーチの代替と考えたり、上位でも正則化を入れたり適切に設計したりして過学習を防げば、自然であろう。)

### Blaschke’s Inclusion Theorem

文献:

https://arxiv.org/html/1512.08161v1

(Karakhanyan, A. L., Blaschke's Rolling Ball Theorem and the Trudinger-Wang Monotone Bending, arXiv:1512.08161v1, 2015.)
<br>

https://escholarship.org/content/qt4dn4d2z1/qt4dn4d2z1.pdf

(Gasiorek, S., On the Dynamics of Inverse Magnetic Billiards, University of California, Santa Cruz, 2019.)
<br>

https://link.springer.com/article/10.1007/s12220-026-02436-7

(Drach, K., The Blaschke Rolling Theorem in Riemannian Manifolds of Bounded Curvature, The Journal of Geometric Analysis, 2026.)

![Blaschke’sInclusionTheorem_The-Blaschke-Rolling-Theorem-in-Riemannian-Manifolds-of-Bounded-Curvature-Thm](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Blaschke%E2%80%99sInclusionTheorem/The-Blaschke-Rolling-Theorem-in-Riemannian-Manifolds-of-Bounded-Curvature-Thm.png)

![Blaschke’sInclusionTheorem_The-Blaschke-Rolling-Theorem-in-Riemannian-Manifolds-of-Bounded-Curvature-Fig1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Blaschke%E2%80%99sInclusionTheorem/The-Blaschke-Rolling-Theorem-in-Riemannian-Manifolds-of-Bounded-Curvature-Fig1.png)

解説:

平面上の2つの凸領域について、境界の曲率を法線方向ごとに比較すれば、接点で位置を合わせたときの領域全体の包含関係が分かる、という定理。

狭義凸であるのならば、任意の方向に大して、その方向を内向き法線に持つ境界上の点が一意に定まるので、比較が可能となる。これの証明には、支持関数と包含の大小関係を用いる([こちら](https://math.jp/glossaries/Fh0ZLVkrX1BAz6UWCXA5)の定理3)

### Carathéodory's Extension Theorem

文献:

https://ja.wikipedia.org/wiki/%E3%82%AB%E3%83%A9%E3%83%86%E3%82%AA%E3%83%89%E3%83%AA%E3%81%AE%E6%8B%A1%E5%BC%B5%E5%AE%9A%E7%90%86

![Caratheodory'sExtensionTheorem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Caratheodory%27sExtensionTheorem/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%82%AB%E3%83%A9%E3%83%86%E3%82%AA%E3%83%89%E3%83%AA%E3%81%AE%E6%8B%A1%E5%BC%B5%E5%AE%9A%E7%90%86>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

最適化との馴染みはやや薄いが、Carathéodory と名のつく定理は複数存在するので、対比の為に記しておく。
混同に注意。

### Carathéodory's Theorem (Convex Hull)

文献:

https://ja.wikipedia.org/wiki/%E3%82%AB%E3%83%A9%E3%83%86%E3%82%AA%E3%83%89%E3%83%AA%E3%81%AE%E5%AE%9A%E7%90%86_(%E5%87%B8%E5%8C%85)#/languages

![Caratheodory'sTheorem(ConvexHull)_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Caratheodory%27sTheorem%28ConvexHull%29/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%82%AB%E3%83%A9%E3%83%86%E3%82%AA%E3%83%89%E3%83%AA%E3%81%AE%E5%AE%9A%E7%90%86_(%E5%87%B8%E5%8C%85)#/languages>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Caratheodorys theorem example.svg](<https://commons.wikimedia.org/wiki/File:Caratheodorys_theorem_example.svg>) / Tom Murphy VII（SVG、DysprosiaのPNGを基に作成） / [BSD 3-Clause License](<https://opensource.org/license/bsd-3-clause>)。

<details><summary>Caratheodorys theorem example.svg のライセンス告知全文</summary>

```text
Copyright © Dysprosia

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

</details>

解説:

証明は[高校数学の美しい物語](https://manabitimes.jp/math/1216)さんに詳しい。

[凸解析―理論と応用](https://www.maruzen-publishing.co.jp/book/b10123316.html)という本の8ページにも記載がある。

ちなみに Carathéodory's Extension Theorem の[Carathéodory](https://en.wikipedia.org/wiki/Constantin_Carath%C3%A9odory)さんと同一人物。

### Cesàro Summation

文献:

https://arxiv.org/abs/2611.14829

(Bauschke, H. H. and Tran, T. T., A Family of Alternating Projection Examples Whose Cesàro Means Fail to Converge Strongly, arXiv:2611.14829, 2026.)
<br>

https://ja.wikipedia.org/wiki/%E3%83%81%E3%82%A7%E3%82%B6%E3%83%AD%E5%92%8C

解説:

通常の意味では収束しない数列でも、最初の $N$ 項の平均を取ると収束することがあるが、この平均を Cesàro平均 (チェザロ平均)と呼ぶ。

級数の部分和にCesàro平均を適用して、その極限を級数の値とする方法をCesàro総和法 (チェザロ総和法)とも呼ぶ。

代表例は、[グランディ級数](https://ja.wikipedia.org/wiki/グランディ級数) $1-1+1-1+\cdots$ など。

最適化では、反復点 $(x_n)$ の他に、平均を取ることで振動が打ち消される場合があるため、平均反復点 $\bar{x}_N$ の収束を調べることもあるよう。

### Cheeger Constant

文献:

https://arxiv.org/pdf/2609.00337

(Fattah, Z., Blaschke–Santaló Diagram for the Volume, the Diameter, and the Cheeger Constant, arXiv:2609.00337, 2026. Blaschke–Santaló diagramというものの文脈で登場している)
<br>

https://en.wikipedia.org/wiki/Cheeger_constant_(graph_theory)

![CheegerConstant_Wiki-graph](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/CheegerConstant/Wiki-graph.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Cheeger_constant_(graph_theory)>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Cheeger constant.svg](<https://commons.wikimedia.org/wiki/File:Cheeger_constant.svg>) / BagLuke / [CC0 1.0](<https://creativecommons.org/publicdomain/zero/1.0/>)。

https://en.wikipedia.org/wiki/Cheeger_constant

![CheegerConstant_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/CheegerConstant/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Cheeger_constant>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

チーガー定数と読むらしい。
グラフの方が解釈が簡単だが、カットの概念に近い。
固有値評価などに応用があるらしいが、あまり理解せず。

### Clarke Regularity

文献:

https://sites.math.washington.edu/~rtr/papers/rtr169-VarAnalysis-RockWets.pdf

(Rockafellar, R. T. and Wets, R. J.-B., Variational Analysis, Springer, 1998. Definition 6.4が集合におけるClarke regularityの定義)
<br>

https://epubs.siam.org/doi/book/10.1137/1.9781611971309

(Clarke, F. H., Optimization and Nonsmooth Analysis, SIAM, 1990. Definition 2.3.4が関数におけるClarke regularityの定義)
<br>

https://doi.org/10.1007/s10208-020-09489-2

(Riis, E. S., Ehrhardt, M. J., Quispel, G. R. W. and Schönlieb, C.-B., A Geometric Integration Approach to Nonsmooth, Nonconvex Optimisation, Foundations of Computational Mathematics, 22, 2022. 同様に関数版の方の出典)

解説:

Clarke regularityは、集合と関数の両方について使われる。

先に集合の場合について。

$C\subset\mathbb R^n$ と $\bar{x}\in C$ を取る。

$C$ が $\bar{x}$ でClarke regularであるとは、$C$ がそこで局所閉であり、かつ $\widehat N_C(\bar{x})=N_C(\bar{x})$ となることである(variational analysis 定義6.4)。

なお、regular normal cone $\widehat{N_C}(\bar{x})$ と normal cone $N_C(\bar{x})$ は、それぞれ次のように定義される(variational analysis 定義6.3):

$$
\begin{align*}
    \widehat{N_C}(\bar{x}) & \coloneqq \left\{ v\in\mathbb R^n \  \middle| \  \langle v,x-\bar{x} \rangle \le o(\| x - \bar{x}\|) \  \forall x \in C \right\}, \\
    N_C(\bar{x})           & \coloneqq \left\{ v\in\mathbb R^n \  \middle| \  \exists (x_k)_{k\ge1} \subset C,\  \exists v_k\in\widehat N_C(x_k),\  x_k\to\bar{x},\  v_k\to v \right\}.
\end{align*}
$$

ただし、$o$ はlittle-o記法。

以下の図をじっくり見比べると分かりやすい。

| Clarke regular | Clarke irregular |
| --- | --- |
| ![ClarkeRegularity_variational_analysis_Fig6-5](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ClarkeRegularity/variational_analysis_Fig6-5.png) | ![ClarkeRegularity_variational_analysis_Fig6-6](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ClarkeRegularity/variational_analysis_Fig6-6.png) |

続いて、関数の場合について。

$f\colon \mathbb R^n\to\mathbb R$ と $\bar{x} \in \mathbb R^n$ を取り、そのある近傍でLipschitz連続であるとする。

$f$ が $\bar{x}$ でClarke regularであるとは、すべての方向 $d\in\mathbb R^n$ で通常の方向微分が存在し、かつ $f'(\bar{x};d)=f^\circ(\bar{x};d)$ となることである(Optimization and nonsmooth analysis 定義2.3.4)。

なお、通常の片側方向微分 $f'(\bar{x};d)$ と Clarke一般化方向微分 $f^\circ(\bar{x};d)$ は、それぞれ次のように定義される(Riisらの定義2.2, 2.10、[細矢祐誉氏によるスライド](https://cf517910.cloudfree.jp/sagarab.pdf)):

$$
\begin{align*}
f'(\bar{x};d) & \coloneqq \lim_{t\downarrow0}\frac{f(\bar{x}+td)-f(\bar{x})}t, \\
f^\circ(\bar{x};d) & \coloneqq \limsup_{\substack{y\to\bar{x}\\t\downarrow0}} \frac{f(y+td)-f(y)}t.
\end{align*}
$$

見てわかる通り、基点を動かしても成立するか? という条件を足したのがClarke regularの要点であり、自然な対応が見て取れる。

### Competitive Ratio

文献:

https://en.wikipedia.org/wiki/Competitive_analysis_(online_algorithm)

https://en.wikipedia.org/wiki/Ski_rental_problem

https://www.kurims.kyoto-u.ac.jp/coss/coss2021/kawase-lecture.pdf

(河瀬康志「オンライン最適化の競合比解析」、組合せ最適化セミナー、2021年。以下の説明はこちらに基づく)

解説:

最小化問題について、最適値が正であるとする。個別のインスタンスに対する競合比は、入力列 $\sigma$、オンラインアルゴリズム $\mathrm{ALG}$, 最適オフラインアルゴリズム $\mathrm{OPT}$ に対し、出力の目的関数値の比として定義され、一般的な競合比は、そのsupとして定義される:

$$
\sup_\sigma \frac{\mathrm{obj}(\mathrm{ALG}(\sigma))}{\mathrm{obj}(\mathrm{OPT}(\sigma))}.
$$

上記のWikipediaにもある、Ski Rental Problemを見ると、その意味が分かりやすい。

スキーに何回行くか分からない状況で、スキー板を買うかレンタルするか、決定したい。
レンタルすると1回あたり1万円で、買うと5万円かかる。
任意の決定的アルゴリズムは、$\ell$ を正の整数または $+\infty$ として、$\ell-1$ 回目までレンタルし、$\ell$ 回目に購入する、という戦略で記述できる。
この時、各 $\sigma$ は、スキーに何回行くか? という情報 $k$ を含むインスタンスであり、$1 \leq k < \infty$ とする。
最適オフラインアルゴリズムでは、$k < 5$ のときに毎回レンタルし、$k \geq 5$ のときに最初から購入すればよく、目的関数値は、$\min(k, 5)$ (万円)となる。
$\ell<+\infty$ なら最悪なのは $k=\ell$ の場合なので、競合比とその下界は次のように計算できる($\ell=+\infty$ の場合の競合比は $+\infty$):

$$
\sup_{k \geq 1} \frac{\mathrm{obj}(\mathrm{ALG}(k))}{\mathrm{obj}(\mathrm{OPT}(k))} = \frac{(\ell-1) + 5}{\min(\ell, 5)} \geq \frac{9}{5} = 1.8.
$$

実際、4回目までレンタルし、5回目に購入する戦略をとると、競合比は1.8となり、これが最適戦略である。

こういった競合比の考え方は、各種のオンラインアルゴリズムの解析で用いられている。

### Composite Optimization

文献:

https://doi.org/10.1137/1.9781611974997

(Beck, A., First-Order Methods in Optimization, SIAM, 2017. Section 10.1などが詳しい。)
<br>

https://en.wikipedia.org/wiki/Proximal_gradient_methods_for_learning

(関連記事。滑らかな項と非滑らかな項の和を最小化する設定を扱う。)

解説:

基本的には以下の加法的複合問題を指し、$f$ の勾配と $g$ の近接作用素を用いて最適化を行う:

$$
\min_x f(x)+g(x).
$$

例えばLassoの目的関数は

$$
\frac12\|Ax-b\|^2+\tau\|x\|_1
$$

で、典型的な滑らかな $f$ と、非滑らかな正則化項 $g$ で記述出来る。

一方で、必ずしも上記の加法的な形式だけを指すとは限らず、別形式の用例もある。

[convex composite optimization](https://epubs.siam.org/doi/10.1137/140993090):

$$
\min_x h(F(x)).
$$

[multi-term composite optimization](https://proceedings.mlr.press/v70/shen17b.html):

$$
\min_x f(x) + \sum_{i=1}^m g_i(x).
$$

[multilevel composite optimization](https://epubs.siam.org/doi/10.1137/20M1312952):

$$
\min_x f_1(x, f_2(x, \dots f_{M-1}(x, f_M(x))\dots)).
$$

Fully composite optimizationの節も参照のこと。

### Copositive Matrix

文献:

https://en.wikipedia.org/wiki/Copositive_matrix

![CopositiveMatrix_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/CopositiveMatrix/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Copositive_matrix>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

半正定値の概念を $x \geq 0$ だけの場合に緩和したもの。

### Cosmic Closure

文献:

https://link.springer.com/chapter/10.1007/978-3-642-02431-3_3

(Rockafellar, R. T. and Wets, R. J.-B., Variational Analysis, Springer, 1998. p.77付近)

<!-- ![CosmicClosure_Variational-Analysis-Cones-and-Cosmic-Closure-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/CosmicClosure/Variational-Analysis-Cones-and-Cosmic-Closure-1.png)
![CosmicClosure_Variational-Analysis-Cones-and-Cosmic-Closure-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/CosmicClosure/Variational-Analysis-Cones-and-Cosmic-Closure-2.png)
![CosmicClosure_Variational-Analysis-Cones-and-Cosmic-Closure-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/CosmicClosure/Variational-Analysis-Cones-and-Cosmic-Closure-3.png) -->

解説:

大雑把には、$\mathbb{R}^n$ に「無限遠の方向」を点として付け加えてコンパクト化したものと言える。

直訳すると、宇宙の閉包だろうか、意図自体は3次元についての説明である、

> For $n=3$, this brings to the picture of the universe as bounded by a `celestial sphere'.

(上記の本、Variational Analysis より引用、celestial sphere は天球のこと)

より汲み取れる。命名がやたら格好良い。

### Cyclical Monotonicity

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

### Danskin's Theorem

文献:

https://en.wikipedia.org/wiki/Danskin%27s_theorem

![Danskin'sTheorem_Wiki-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Danskin%27sTheorem/Wiki-1.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Danskin%27s_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![Danskin'sTheorem_Wiki-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Danskin%27sTheorem/Wiki-2.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Danskin%27s_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![Danskin'sTheorem_Wiki-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Danskin%27sTheorem/Wiki-3.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Danskin%27s_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![Danskin'sTheorem_Wiki-4](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Danskin%27sTheorem/Wiki-4.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Danskin%27s_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

minimax問題などにおける関数の勾配や劣勾配の計算に使われる定理。
見れば分かる通り、もし最適解が一意でかつ(ラフな意味で)病的でなければ、これはかなり自明。
本当に大切なのは、むしろ最適解が複数ある場合や、滑らかでない場合だろう。

### Decision-Focused Learning

文献:

https://nttdocomo-developers.jp/entry/2025/12/17/090000_0

![DecisionFocusedLearning_NTT-Docomo-RandD](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/DecisionFocusedLearning/NTT-Docomo-RandD.png)

解説:

記事先の画像にある通りだが、予測誤差の最小化ではなく、意思決定の質の最適化をしましょうという話。

標準的なアプローチはPFL。

> まず未知のパラメータを機械学習モデルで予測し，その予測値をソルバーに入力して解を得るという Prediction-focused Learning (PFL) の枠組み

一方で、ここで提案されているのは、DFL。

> 単に機械学習で予測値と真値の距離を縮めるだけでは，必ずしもビジネス上のゴール（目的関数の最適化）に直結しない場合があります．そこで，予測自体の誤差ではなく，最終的な意思決定の質（コスト）を最小化するようにモデルを訓練させる Decision-Focused Learning (DFL) というアプローチが注目されています．DFLのサーベイ論文としてMandi et al. (2024)があります．

### Differential Privacy

文献:

https://en.wikipedia.org/wiki/Differential_privacy

https://en.wikipedia.org/wiki/Local_differential_privacy

https://en.wikipedia.org/wiki/Randomized_response

https://arxiv.org/abs/0903.4510

(Gupta, A., Ligett, K., McSherry, F., Roth, A. and Talwar, K., Differentially Private Combinatorial Optimization, arXiv:0903.4510, 2009.)
<br>

https://www.cs.ucdavis.edu/~franklin/ecs289/2010/dwork_2008.pdf

(Dwork, C., Differential Privacy: A Survey of Results, TAMC, LNCS 4978:1–19, 2008.)

![DifferentialPrivacy_Differential-Privacy-A-Survey-of-Results](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/DifferentialPrivacy/Differential-Privacy-A-Survey-of-Results.png)

解説:

Differential Privacyというのがあり、これはデータのプライバシーを守りながら統計的処理を行うフレームワークのこと。

Randomized Response (確率的応答法)が代表例。
正直には答えにくいアンケートを行う。
回答者は質問者に見えないところで、公平なコインを投げる。
表なら、正直に答える。裏なら、もう一度公平なコインを投げ、その表裏でYes/Noを選ぶ。

離散出力の場合、局所差分プライバシーの定義では、任意の真の回答 $x,x'$ と観測される回答 $y$ に対して、

$$
\Pr[M(x)=y]\leq e^\varepsilon\Pr[M(x')=y]
$$

が成立することを要求する。ここで、$M$ は上記のようなアルゴリズムを指す。

例えば、Yes が観測される確率は、真の回答が Yes の場合は $3/4$、No の場合は $1/4$ である。No が観測される場合も同様。
よって、真の回答の違いによる同一の回答の出力確率の比は最大で $3$ となる。
したがって、上記の不等式を満たす最小の $\varepsilon$ は $e^\varepsilon=3$ より $\varepsilon=\log 3$ なので、この方法は $\varepsilon=\log 3$ の局所差分プライバシーを満たす。

これらに基づいた話を、最適化で行う。データに紐づくプライバシーを守りながら、最適化を行う。

### Dini Derivative

文献:

https://en.wikipedia.org/wiki/Dini_derivative

![DiniDerivative_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/DiniDerivative/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Dini_derivative>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

単純な片側極限と比較すると分かりやすい。

$$
\begin{align*}
f'_+(x) &= \lim_{h\downarrow 0} \frac{f(x+h)-f(x)}{h},\\
\overline D_+ f(x) &= \limsup_{h\downarrow 0} \frac{f(x+h)-f(x)}{h},\\
\underline D_+ f(x) &= \liminf_{h\downarrow 0} \frac{f(x+h)-f(x)}{h}.
\end{align*}
$$

例えば、

$$
f(x)=
\begin{cases}
x\sin(1/x), & x\neq 0,\\
0, & x=0.
\end{cases}
$$

を考えると、

$$
\begin{align*}
f'_+(0) &= \text{does not exist},\\
\overline D_+ f(0) &= +1,\\
\underline D_+ f(0) &= -1.
\end{align*}
$$

となる。

![DiniDerivative_xsin1x](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/DiniDerivative/xsin1x.png)

0に近づくにつれて通常の導関数が正負の無限大へ向かって振動することも踏まえると、中々に便利な概念で感心する。

### Eckart–Young–Mirsky Theorem

文献:

https://en.wikipedia.org/wiki/Low-rank_approximation

![EckartYoungMirskyTheorem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/EckartYoungMirskyTheorem/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Low-rank_approximation>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

行列の低ランク近似をフロベニウスノルムによって定式化した際、その最適解は特異値分解によって得られることを示す定理。

定理自体は有名だが、このような名前がついていることは知名度が低いかも知れない。

お三方とも1900年代の数学者らしい。

### Ekeland's Variational Principle

文献:

https://en.wikipedia.org/wiki/Ekeland%27s_variational_principle

![Ekeland'sVariationalPrinciple_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Ekeland%27sVariationalPrinciple/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Ekeland%27s_variational_principle>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://link.springer.com/book/10.1007/b97543

(Facchinei, F. and Pang, J.-S., Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I, Springer, 2003.)

![Ekeland'sVariationalPrinciple_Finite-Dimensional-Variational-Inequalities-and-Complementarity-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Ekeland%27sVariationalPrinciple/Finite-Dimensional-Variational-Inequalities-and-Complementarity-Problems.png)

解説:

後者の画像を基に説明すると、$u$ が $\varepsilon$-近似解であるときに、$u$ の近傍にある $\bar{x}$ が、元の問題でも $\varepsilon$-近似解であり、かつ摂動問題の一意な大域的最小解になる、というのが主張。

厳密な大域的最小解として記述できるのが嬉しい。元の問題に最小解が存在しなくても適用できる。

前者のWikipediaの定理は、その2条件を満たす $v$ の存在を主張しているが、これが後者の $\bar{x}$ に対応する (前者の $\varepsilon$ は後者の $\delta$ に対応する)。

### Epi-Convergence

文献:

https://en.wikipedia.org/wiki/Epi-convergence

![EpiConvergence_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/EpiConvergence/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Epi-convergence>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![EpiConvergence_Wiki-Relation-to-minimization-problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/EpiConvergence/Wiki-Relation-to-minimization-problems.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Epi-convergence>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

具体例があまりネットになかったので、以下に簡単な例を示す。

左は点ごとには収束しないにもかかわらずEpi-Convergenceが起きる例、右は極限で最小点集合が拡大し $\lim \operatorname{argmin} f_n \subsetneq \operatorname{argmin} f$ となる例を示す。

![EpiConvergence_epi_convergence_examples](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/EpiConvergence/epi_convergence_examples.png)

似た概念に[Gamma-Convergence](https://en.wikipedia.org/wiki/%CE%93-convergence)というのもあるらしい。

### Euclidean Bottleneck Steiner Tree Problem

文献:

https://arxiv.org/abs/2611.05733

(Braun, G. P., Fampa, M., Maculan, N. and Pinto, R. V., Mixed-Integer Second-Order Cone Formulations for the Euclidean Bottleneck Steiner Tree Problem in $\mathbb{R}^d$, arXiv:2611.05733, 2026.)

![EuclideanBottleneckSteinerTreeProblem_Mixed-Integer-Second-Order-Cone-Formulations-for-the-Euclidean-Bottleneck-Steiner-Tree-Problem-in-R-d](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/EuclideanBottleneckSteinerTreeProblem/Mixed-Integer-Second-Order-Cone-Formulations-for-the-Euclidean-Bottleneck-Steiner-Tree-Problem-in-R-d.png)

解説:

頭文字を取ってEBSTPとも。通常のSteiner Tree Problemが辺長の合計の最小化をするのに対し、こちらはbottleneck、つまり、最大の辺長の最小化をしている。違いは上図を見ると分かりやすい。

端点以外に高々 $k$ 個の節点しか追加できないという制約がつく。もし無限に節点を追加できるのなら、答えは0になるからである。

### Exponential Time Hypothesis

文献:

https://en.wikipedia.org/wiki/Exponential_time_hypothesis

https://doi.org/10.1006/jcss.2000.1727

(Impagliazzo, R. and Paturi, R., On the Complexity of k-SAT, Journal of Computer and System Sciences, 2001.)

解説:

指数時間仮説、ETHとも。
$n$ 変数の3-SATについて、ある定数 $c>0$ が存在し、$O(2^{cn})$ 時間のアルゴリズムが存在しないという仮説。
したがって、ETHの下では $2^{o(n)}$ 時間の3-SATアルゴリズムも存在しない。
もしこれが正しければ、$P\ne NP$ が示される。

関連するStrong Exponential Time Hypothesis (SETH) は、任意の $\varepsilon>0$ に対し、ある節幅 $k$ の $k$-SATが $O((2-\varepsilon)^n)$ 時間では解けない、というより強い仮説。

2026年現在、反証が主張されており、3-SATを決定論的な $2^{o(n)}$ 時間で解くアルゴリズムを与えられるとされている。
正しければSETHも偽になるが、$\mathrm P=\mathrm{NP}$ の解決ではないので注意。

### Factored Gradient Descent

文献:

https://arxiv.org/abs/2610.19477

(Chen, Y., Zhang, J. and Zhang, L., Convergence Rates of Factorized Gradient Descent for Overparameterized Asymmetric Matrix Sensing with Balancing Regularization, arXiv:2610.19477, 2026.)
<br>

https://proceedings.mlr.press/v49/bhojanapalli16.pdf

(Bhojanapalli, S., Kyrillidis, A. and Sanghavi, S., Dropping Convexity for Faster Semi-definite Optimization, PMLR, 49, 2016.)

![FactoredGradientDescent_Dropping-Convexity-for-Faster-Semi-definite-Optimization](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FactoredGradientDescent/Dropping-Convexity-for-Faster-Semi-definite-Optimization.png)

解説:

低ランク行列 $X$ を直接最適化する代わりに、小さな行列の積として表現し、その因子に対して勾配降下法を適用する手法を主に指しているようである。

### Feasibility Jump

文献:

https://link.springer.com/article/10.1007/s12532-023-00234-8

(Luteberget, B. and Sartor, G., Feasibility Jump: An LP-Free Lagrangian MIP Heuristic, Mathematical Programming Computation, 2023.)

解説:

上記提案論文のAbstractからの要約:

Feasibility Jump(FJ)は、混合整数線形計画問題 (MIP) の実行可能解を高速に見つけるためのヒューリスティック。

実行可能解が存在しても必ず発見できるとは限らず、得られた解の最適性は一般に保証されず、実行不可能性も判定できないが、LPを使わないMIPヒューリスティックを競うMIP 2022 Computational CompetitionでFJに基づく解法が1位を獲得した。

任意の変数への値の割り当てから出発し、変数を1つ選んで、制約違反に関する重み付き和を最小にする値へ更新する操作を繰り返す。この重みはラグランジュ乗数に対応する。いくつかの問題では重くなりがちな、連続緩和問題の解を必要としないのも特徴。

### Fine-Grained Complexity

文献:

https://en.wikipedia.org/wiki/Fine_grained_complexity

https://doi.org/10.1109/FOCS.2010.67

(Vassilevska Williams, V. and Williams, R., Subcubic Equivalences Between Path, Matrix and Triangle Problems, FOCS, 2010.)

解説:

日本語では詳細計算量などと呼ばれる。
多項式時間で解けるかどうかより細かく、例えば $\mathcal{O}(n^2)$ 時間かかる問題が $\mathcal{O}(n^{2-\varepsilon})$ 時間に改善できるのか、などを議論する。

NP困難性が主に「多項式時間で解けるか」を区別するのに対し、こちらは既に多項式時間アルゴリズムがある問題にも有用。

Wikipediaでは、

- Strong Exponential Time Hypothesis (SETH)
- the Orthogonal Vectors hypothesis (OV)
- the 3-SUM hypothesis
- the All-Pairs Shortest Paths (APSP) hypothesis

のいずれかに基づいて議論されることが多いと書かれている。
ただし、2026年現在、OV仮説以外は反証したとする報告がある。

大まかには、以下のような仮説である。$\varepsilon>0$ を任意の定数とする。

- SETH: ある $k \geq 3$ が存在して、$n$ 変数の $k$-SAT を $\mathcal{O}((2-\varepsilon)^n)$ 時間で解くアルゴリズムは存在しない。
- OV: $n$ 個の $d=\omega(\log n)$ 次元ブールベクトルから直交するペアを検出する問題は、$\mathcal{O}(n^{2-\varepsilon})$ 時間では解けない。
- 3SUM: $n$ 個の整数から和がゼロとなる3要素を検出する問題は、$\mathcal{O}(n^{2-\varepsilon})$ 時間では解けない。
- APSP: $n$ 頂点の重み付きグラフにおける全点対最短経路問題は、$\mathcal{O}(n^{3-\varepsilon})$ 時間では解けない。

### Fixed Point

文献:

https://iiduka.net/intro/researches/fixedpoint

(飯塚先生のHP)

<!-- ![FixedPoint_iiduka](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedPoint/iiduka.png) -->

https://www.ohmsha.co.jp/book/9784274230066.html

(飯塚秀明『連続最適化アルゴリズム』、オーム社、2023年。7章が不動点近似法について詳しい)
<br>

https://www.ism.ac.jp/~mirai/sscoke/2021/

(飯塚先生の講義資料)

解説:

上記の「連続最適化アルゴリズム」という書籍の第7章で扱われている、$T \colon C\to C$ の不動点 $x^\ast=T(x^\ast)$ を求める問題に対する、3つの代表的反復法は以下の通りである。

| 手法                             | 更新式                                 |
| :------------------------------: | :------------------------------------: |
| Banach の不動点近似法            | $x_{k+1}=T(x_k)$                       |
| Krasnosel'skiĭ–Mann 不動点近似法 | $x_{k+1}=x_k+\alpha_k (T(x_k)-x_k)$    |
| Halpern 不動点近似法             | $x_{k+1}=T(x_k)+\alpha_k (x_0-T(x_k))$ |

例として $n=2$ かつ $T$ を30度回転とした場合の、各反復法の挙動を比較する。([実装](https://github.com/HirokiHamaguchi/QiitaArticles/tree/main/20260827_OptimizationWords/FixedPoint/rotation.py))

![FixedPoint_rotation](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedPoint/rotation.png)

### Fixed-Parameter Tractability

文献:

https://en.wikipedia.org/wiki/Parameterized_complexity

解説:

具体例として、頂点被覆問題を考える。頂点数 $n$ の無向グラフに対し、高々 $k$ 個の頂点を選び、すべての辺の少なくとも一方の端点を選択できるかを判定したい。

この問題はNP完全であり、素朴な全探索では $\binom{n}{k}$ 通りの候補を調べる必要がある。青が選択した $k$ 頂点、オレンジが被覆されていない辺、緑が正解を表す。

![FixedParameterTractability_Vertex-Cover-Exhaustive](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedParameterTractability/Vertex-Cover-Exhaustive.png)

しかし、$k$ が十分小さい場合は効率的に解ける。未被覆の辺に着目すると、その両端の少なくとも一方は必ず選ぶ必要があるので場合分け出来る。下図では黒く太く描画した辺で場合分けをしている。探索木の深さは高々 $k$ なので、計算量は高々 $\mathcal{O}(2^k n^2)$ となる。

![FixedParameterTractability_Vertex-Cover-Branching](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedParameterTractability/Vertex-Cover-Branching.png)

この例から、単に問題の入力サイズ $n$ だけに着目すると難しいが、その問題が持つパラメータ $k$ が十分小さい固定値だと、効率的に解ける、特に、$n$ の指数が $k$ に依存しないことがあると分かる。
このようなパラメータに着目する計算量理論をParameterized Complexityと呼ぶ。

特に、[計算可能関数](https://ja.wikipedia.org/wiki/%E8%A8%88%E7%AE%97%E5%8F%AF%E8%83%BD%E9%96%A2%E6%95%B0) $f$ を用いて、$f(k) n^{\mathcal{O}(1)}$ 時間で解けるならFixed Parameter Tractableといい、このようなパラメータ化問題のクラスをFPTと呼ぶ。

### Frank–Wolfe Theorem

文献:

https://onlinelibrary.wiley.com/doi/10.1002/nav.3800030109

(Frank, M. and Wolfe, P., An Algorithm for Quadratic Programming, Naval Research Logistics Quarterly, 1956. 東大のシステムからでも結局見られなかったが、これが起源らしい)
<br>

https://pubsonline.informs.org/doi/abs/10.1287/opre.20.1.165

(Blum, E. and Oettli, W., Direct Proof of the Existence Theorem for Quadratic Programming, Operations Research, 1972.)

解説:

Frank–Wolfe法と混同しやすいが、別物。

二次関数を空でない多面体上で最小化するとき、目的関数が下に有界なら最小値が実際に達成されるという主張。

論文になるくらいなので、割と証明は面倒らしい。

### Fredholm Alternative

文献:

https://en.wikipedia.org/wiki/Fredholm_alternative

![FredholmAlternative_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FredholmAlternative/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Fredholm_alternative>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://www.ism.ac.jp/~mirai/sscoke/2026/

(松井先生の講義資料, 10ページ辺り)

<!-- ![FredholmAlternative_sscoke2026-tomomi-matsui](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FredholmAlternative/sscoke2026-tomomi-matsui.png) -->

解説:

実行列 $A \in \mathbb{R}^{m \times n}$ と $b \in \mathbb{R}^m$ に対し、$P: A x = b$ か $D: y^\top A = 0^\top, y^\top b \neq 0$ のどちらか丁度1つのみが解を持つという定理。
まず、両方の解 $x^\ast, y^\ast$ が存在すると仮定すると、次のように矛盾が導かれる。

$$
\begin{equation*}
    0 = 0^\top x^\ast = (y^\ast)^\top A x^\ast = (y^\ast)^\top b \neq 0
\end{equation*}
$$

これで、両方が同時に解を持つことはないと分かる。

一方、$P$ に解がなければ $b \notin \mathrm{Im}(A) = \ker(A^\top)^\perp$ なので、$b$ は $\ker(A^\top)$ の全ての元と直交するわけではない。
ここで、$b$ と直交しない元 $y \in \ker(A^\top)$ を取る。
$y \in \ker(A^\top) \iff A^\top y = 0 \iff y^\top A = 0^\top$ であり、さらに $y^\top b \neq 0$ なので、$D$ に解が存在することになる。
よって、二者択一性が示される。

[Farkas' lemmaのcorollary](https://en.wikipedia.org/wiki/Farkas%27_lemma)として得られる。

### Fully Composite

文献:

https://epubs.siam.org/doi/abs/10.1137/21M1410063

(Doikov, N. and Nesterov, Y., High-Order Optimization Methods for Fully Composite Problems, SIAM Journal on Optimization, 32(3):2402–2427, 2022. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).)

![FullyComposite_High-Order-Optimization-Methods-for-Fully-Composite-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FullyComposite/High-Order-Optimization-Methods-for-Fully-Composite-Problems.png)

解説:

例としては、

- Optimization with functional constraints,
- Additive composite minimization,
- Functional composite minimization,
- Functional and additive composition,
- Composition with linear mapping

などとなっていく。

この統一性・抽象性が大事に思われる。

### Generalized Cauchy Point

文献:

https://doi.org/10.1007/978-0-387-40065-5

(Nocedal, J. and Wright, S. J., Numerical Optimization, 2nd ed., Springer, 2006. Algorithm 4.4など)

<!-- ![GeneralizedCauchyPoint_Numerical-Optimization](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedCauchyPoint/Numerical-Optimization.png) -->

https://doi.org/10.1137/0916069

(Byrd, R. H., Lu, P., Nocedal, J. and Zhu, C., A Limited Memory Algorithm for Bound Constrained Optimization, SIAM Journal on Scientific Computing, 1995. Section 2など)

<!-- ![GeneralizedCauchyPoint_A-Limited-Memory-Algorithm-for-Bound-Constrained-Optimization-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedCauchyPoint/A-Limited-Memory-Algorithm-for-Bound-Constrained-Optimization-1.png)

![GeneralizedCauchyPoint_A-Limited-Memory-Algorithm-for-Bound-Constrained-Optimization-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedCauchyPoint/A-Limited-Memory-Algorithm-for-Bound-Constrained-Optimization-2.png)

![GeneralizedCauchyPoint_A-Limited-Memory-Algorithm-for-Bound-Constrained-Optimization-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedCauchyPoint/A-Limited-Memory-Algorithm-for-Bound-Constrained-Optimization-3.png) -->

解説:

正式な用語と言えるかどうかやや怪しく、注意が必要。

まず、Wright, Stephen J., and Jorge Nocedal. "Numerical optimization." の方で触れられているのは、信頼領域法の文脈においてであり、定義もやや曖昧である。

[これ](https://math.stackexchange.com/questions/2432486/generalized-cauchy-point-calculation)などが参考になるかも知れない。

Richard H. Byrd, Peihuang Lu, Jorge Nocedal, and Ciyou Zhu. "A Limited Memory Algorithm for Bound Constrained Optimization." の方では、少なくとも私の理解する限りにおいて異なる定義がされているように思われる。

こちらはSciPyのL-BFGS-B法の実装において重要な概念であり、実際に[コメント](https://github.com/scipy/scipy/blob/cacd2b498be80256532b8751f74a1bdba0c7880d/scipy/optimize/src/lbfgsb.c#L614)で参照されている。

このGCPはかなり偉い。
Box制約、つまり変数 $x$ の第 $i$ 成分が $l_i \leq x_i \leq u_i$ という制約が複数ある状況を考える。
制約なしで求まった準ニュートン方向に対し、それがBox外に出てしまうとしよう。
この時、純粋にはBoxに対する射影を考えて、それを次の反復点とするのが自然な考え方である。
しかし、この点は実は最適ではない。適切に2次元上で図を描くと簡単な反例があることはすぐ分かる。
GCPでは、Box制約に沿って折れ曲がりながら伸びていく領域において、陽に構築された目的関数の2次近似の最小値を求めるとしている。
これは私も実験したが、単純な射影よりも優れた反復点を返すので、全体の計算時間で見てもかなり速い。
また、その為のアルゴリズムとしてL-BFGSの低ランク性を活用しており、そこも偉いポイントである。
やや複雑なのが難点。

### Generalized Gradient

文献:

https://epubs.siam.org/doi/10.1137/1.9781611971309.ch2

(Clarke, F. H., Optimization and Nonsmooth Analysis, SIAM, 1990.)

![GeneralizedGradient_Optimization-and-Nonsmooth-Analysis-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedGradient/Optimization-and-Nonsmooth-Analysis-1.png)

![GeneralizedGradient_Optimization-and-Nonsmooth-Analysis-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedGradient/Optimization-and-Nonsmooth-Analysis-2.png)

解説:

[Clarke subdifferential](https://link.springer.com/article/10.1007/s10208-020-09489-2)とも。

局所Lipschitz連続な $f\colon\mathbb R^n\to\mathbb R$ に対し、一般化方向微分を用いて、

$$
\partial_C f(x)\coloneqq\left\{v\in\mathbb R^n\mid \langle v,d\rangle\leq f^\circ(x;d)\quad\forall d\in\mathbb R^n\right\}
$$

と定義される。

例えば、$|x|$ では $\partial_C f(0)=[-1,1]$ であり、凸関数の場合は一般化方向微分と通常の方向微分が一致する為、[通常の劣微分に一致する](https://web.stanford.edu/class/ee364b/lectures/subgradients_slides.pdf#page=33)。

### Generalized Jacobian

文献:

https://en.wikipedia.org/wiki/Clarke's_generalized_Jacobian

https://epubs.siam.org/doi/10.1137/1.9781611971309.ch2

(Clarke, F. H., Optimization and Nonsmooth Analysis, SIAM, 1990.)

![GeneralizedJacobian_Optimization-and-Nonsmooth-Analysis](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedJacobian/Optimization-and-Nonsmooth-Analysis.png)

解説:

[Generalized Gradient](#generalized-gradient)のベクトル値関数版。

局所Lipschitz連続な $F\colon\mathbb R^n\to\mathbb R^m$ の微分可能な点 (なお、[Rademacherの定理](#rademachers-theorem)より殆ど至る点で微分可能) 全体を $D_F$ として(なお、上記画像では、$\Omega_F$ が微分不可能な点集合を表している)、

$$
\begin{align*}
    \partial_B F(x) &\coloneqq \left\{V\in\mathbb R^{m\times n}\mid \exists (x_k)_{k\geq 1}\subset D_F,\ x_k\to x,\ JF(x_k)\to V\right\},\\
    \partial_C F(x) &\coloneqq \operatorname{conv}\partial_B F(x)
\end{align*}
$$

と定めたとき、前者をB-subdifferential、後者をClarke generalized Jacobianという。

特に $\nabla f$ が局所Lipschitz連続なとき、$F=\nabla f$ としたものが $f$ のClarke generalized Hessian。

### Generalized Moment Problem

文献:

https://arxiv.org/abs/2608.24184

(Tran, H. A. and Soh, Y. S., Quadratic Optimization over Probability Measures with Coupling Constraints, arXiv:2608.24184, 2026. この文献の[9]が下にあたる)
<br>

https://books.google.co.jp/books?id=lFi7CgAAQBAJ

(Lasserre, J. B., Moments, Positive Polynomials and Their Applications, Imperial College Press, 2010.)

![GeneralizedMomentProblem_Moments,-Positive-Polynomials-and-Their-Applications](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GeneralizedMomentProblem/Moments%2C-Positive-Polynomials-and-Their-Applications.png)

解説:

未知の測度を変数とし、その[モーメント](https://ja.wikipedia.org/wiki/%E3%83%A2%E3%83%BC%E3%83%A1%E3%83%B3%E3%83%88_(%E6%95%B0%E5%AD%A6))に関する線形制約の下で測度の線形汎関数を最適化する無限次元線形計画問題である。
データが多項式の場合は[the moment Sum-of-squares (SOS) hierarchy](https://arxiv.org/abs/2608.24184)による半正定値計画緩和で近似できる。

### Gradient Checkpointing

文献:

https://zenn.dev/boh_mouse/articles/b207cf803da960

https://arxiv.org/abs/1604.06174

(Chen, T., Xu, B., Zhang, C. and Guestrin, C., Training Deep Nets with Sublinear Memory Cost, arXiv:1604.06174, 2016.)

解説:

Gradient Checkpointingは、誤差逆伝播法における勾配計算において、中間出力を一部のみ残して破棄し、逆伝播時に再計算することでメモリコストを削減する手法のこと。

$n$ 層の逐次的ネットワークで、各層の中間出力サイズが $\mathcal{O}(1)$ 程度のものを考える。普通に全ての中間出力を保存する場合は、空間計算量は $\mathcal{O}(n)$ となる。

一方で、約 $\sqrt{n}$ 層ごとに中間出力を保存する場合、保存するチェックポイントと、再計算時に1区間内で保持する中間出力はそれぞれ $\mathcal{O}(\sqrt{n})$ 個なので、 $\mathcal{O}(\sqrt{n})$ に空間計算量を削減できる。
発想としては平方分割に極めて近い。

なお、このオーダーは一般の計算グラフで常に成立する訳ではないので、そこは注意が必要。

また、一度削除した順方向の中間出力を、逆伝播時に再計算するので、計算時間は増加する。
上記論文では、モデル構造やチェックポイントの配置によって多少変わるものの、ImageNet に対する1,000層の ResNet の実験で約30%の実行時間増加が報告されている。

最適化の文脈で言えば、数値実験を回していてメモリが不足した時に検討しうる手法の一つ。

### Graphical Lasso

文献:

https://en.wikipedia.org/wiki/Graphical_lasso

![GraphicalLasso_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GraphicalLasso/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Graphical_lasso>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![GraphicalLasso_Wiki-multivariate-normal-distribution](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GraphicalLasso/Wiki-multivariate-normal-distribution.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Graphical_lasso>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Multivariate Gaussian.png](<https://commons.wikimedia.org/wiki/File:Multivariate_Gaussian.png>) / Piotrg~commonswiki / [CC BY-SA 3.0](<https://creativecommons.org/licenses/by-sa/3.0/>)。

https://hastie.su.domains/Papers/graph.pdf

(Friedman, J., Hastie, T. and Tibshirani, R., Sparse Inverse Covariance Estimation with the Lasso, 2007.)

解説:

Graphical Lassoという名前であるが、グラフ要素は手法自体には出てこない。本質的にやっていることは多変量正規分布の逆共分散行列(精度行列、precision matrixとも)を、$L_1$ 正則化付きの最尤推定によって疎に推定すること。

目的関数は、多変量正規分布の負の対数尤度に $L_1$ 正則化項を加えることで得られる。これで疎性が出てくる。通常の Lasso は回帰係数を疎にするのに対し、Graphical Lasso は精度行列を疎にして条件付き独立構造を推定している。

共分散行列が正定値の多変量正規分布では、精度行列の $(i, j)$ 成分がゼロであること($i \neq j$)と、変数 $X_i$ と $X_j$ が残りの全ての変数を条件として独立であることが同値になる。
その為、変数を頂点とし、推定した精度行列の非ゼロの非対角成分に対応する辺を結んだ無向グラフは、推定されたガウス分布の条件付き依存構造を表す。

### Growth Condition

文献:

https://pubsonline.informs.org/doi/abs/10.1287/moor.2017.0889

(Drusvyatskiy, D. and Lewis, A. S., Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods, Mathematics of Operations Research, 2018.)

![GrowthCondition_Error-Bounds,-Quadratic-Growth,-and-Linear-Convergence-of-Proximal-Methods](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GrowthCondition/Error-Bounds%2C-Quadratic-Growth%2C-and-Linear-Convergence-of-Proximal-Methods.png)

https://arxiv.org/pdf/2608.20642

(Lewis, A. S. and Pirani, F. M., Strong Growth and Goldstein Subgradients in Piecewise Smooth Optimization, arXiv:2608.20642, 2026. [12]が上の文献にあたる)

![GrowthCondition_Strong-growth-and-Goldstein-subgradients-in-piecewise-smooth-optimization](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/GrowthCondition/Strong-growth-and-Goldstein-subgradients-in-piecewise-smooth-optimization.png)

解説:

最適値からの目的関数値の差が解集合までの距離に応じてどれだけ増えるかを下から評価する正則性条件。
近接勾配法などの線形収束を導くために用いられる。

### Hadamard Manifold

文献:

https://en.wikipedia.org/wiki/Hadamard_manifold

![HadamardManifold_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HadamardManifold/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Hadamard_manifold>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://arxiv.org/pdf/2609.00540

(Ferreira, O. P., Gonçalves, M. L. N., González, A. M. and Louzeiro, M. S., Projected Gradient Method on Hadamard Manifolds, arXiv:2609.00540, 2026. Hadamard Manifolds上の射影勾配法が調べられている)

解説:

書いてある通りだが、断面曲率がどこでも0以下な、完備で単連結なリーマン多様体。

ユークリッド空間が断面曲率0の例。
双曲空間が断面曲率負で一定の例。
正定値対称行列の空間が断面曲率負で非一定の例。

[Cartan–Hadamard theorem](https://en.wikipedia.org/wiki/Cartan%E2%80%93Hadamard_theorem)が成立することが重要。
Hadamard manifoldに対して、指数写像 $\exp_p$ が滑らかな被覆写像(smooth covering map)であり、$M$ の普遍被覆空間は $\mathbb R^n$ と微分同相である。さらに、$M$ が単連結である場合には、$M$ 自身が $\mathbb R^n$ と微分同相になる([Introduction to Riemannian Manifolds](https://link.springer.com/book/10.1007/978-3-319-91755-9), Theorem 12.8)。

### Hausdorff Distance

文献:

https://en.wikipedia.org/wiki/Hausdorff_distance

![HausdorffDistance_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HausdorffDistance/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Hausdorff_distance>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Hausdorff distance sample.svg](<https://commons.wikimedia.org/wiki/File:Hausdorff_distance_sample.svg>) / Rocchini / [CC BY 3.0](<https://creativecommons.org/licenses/by/3.0/>)。

解説:

Pompeiu–Hausdorff distanceとも。簡単に言えば集合同士の一番遠い点の距離を測っている。

Wikiの定義において、$X$ を地球の表面、$Y$ を陸の表面とすると、[point Nemo](https://ja.wikipedia.org/wiki/%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88%E3%83%BB%E3%83%8D%E3%83%A2)、つまり、陸から最も遠い地点の、陸からの距離は、正にHausdorff distanceで表される、ということが[Wiki](https://en.wikipedia.org/wiki/Hausdorff_distance#Applications)にも書いてある。

### Heavy-Ball Method

文献:

https://www.sciencedirect.com/science/article/pii/0041555364901375

(Polyak, B. T., Some Methods of Speeding Up the Convergence of Iteration Methods, USSR Computational Mathematics and Mathematical Physics, 1964. 提案論文。)
<br>

https://ieeexplore.ieee.org/document/7330562

(Ghadimi, E., Feyzmahdavian, H. R. and Johansson, M., Global Convergence of the Heavy-Ball Method for Convex Optimization, ECC, 2015.)

![HeavyBallMethod_Global-convergence-of-the-Heavy-ball-method-for-convex-optimization-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HeavyBallMethod/Global-convergence-of-the-Heavy-ball-method-for-convex-optimization-1.png)

![HeavyBallMethod_Global-convergence-of-the-Heavy-ball-method-for-convex-optimization-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HeavyBallMethod/Global-convergence-of-the-Heavy-ball-method-for-convex-optimization-2.png)

解説:

Nesterovの加速勾配法との違いに注意。
計算量の比較などをしようとすると、流石に長くなりすぎるのでここでは省略するが、いつか書きたい。

### Hilbert Space

文献:

https://en.wikipedia.org/wiki/Hilbert_space

https://mathlandscape.com/hilbert/

解説:

ヒルベルト空間は、実または複素内積空間であって、さらに内積によって誘導されるノルム $\|x\|=\sqrt{\langle x,x\rangle}$ に関して完備距離空間をなす(Cauchy列が収束する)ものを指す。
要は完備内積空間。

|                  | ノルム       | 内積           |
| ---------------- | ------------ | -------------- |
| 完備性を課さない | ノルム空間   | 内積空間       |
| 完備性を課す     | バナッハ空間 | ヒルベルト空間 |

ヒルベルト空間上での最適化も数多く研究されている。

### Hoffman–Pereira Matrix

文献:

https://arxiv.org/abs/2609.01010

(Baek, J. and Vargas, L. F., Sum-of-Squares Certificates for Copositive Matrices via Recursive Identities: The de Klerk-Pasechnik Conjecture and Hoffman-Pereira Matrices, arXiv:2609.01010, 2026. この論文に登場していた)
<br>

https://www.sciencedirect.com/science/article/pii/009731657390006X

(Hoffman, A. J. and Pereira, F., On Copositive Matrices with −1, 0, 1 Entries, Journal of Combinatorial Theory, Series A, 1973. 初出論文。)

![HoffmanPereiraMatrix_On-copositive-matrices-with-−1,-0,-1-entries](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HoffmanPereiraMatrix/On-copositive-matrices-with-%E2%88%921%2C-0%2C-1-entries.png)

https://www.sciencedirect.com/science/article/pii/S0024379520304171

(Anstreicher, K. M., Testing Copositivity via Mixed–Integer Linear Programming, Linear Algebra and its Applications, 2021.)

<!-- ![HoffmanPereiraMatrix_Testing-copositivity-via-mixed–integer-linear-programming](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HoffmanPereiraMatrix/Testing-copositivity-via-mixed%E2%80%93integer-linear-programming.png) -->

解説:

copositiveだが半正定値行列+非負行列という形で書けない (exceptionalである)。

```Python
import cvxpy as cp
import numpy as np

H = np.array([
    [ 1,-1, 1, 0, 0, 1,-1],
    [-1, 1,-1, 1, 0, 0, 1],
    [ 1,-1, 1,-1, 1, 0, 0],
    [ 0, 1,-1, 1,-1, 1, 0],
    [ 0, 0, 1,-1, 1,-1, 1],
    [ 1, 0, 0, 1,-1, 1,-1],
    [-1, 1, 0, 0, 1,-1, 1]
], dtype=float)

P = cp.Variable((7, 7), symmetric=True)
N = cp.Variable((7, 7), symmetric=True)

constraints = [
    H == P + N,
    P >> 0,      # P is PSD
    N >= 0       # entrywise nonnegative
]

prob = cp.Problem(cp.Minimize(0), constraints)
prob.solve()

print(prob.status)
```

これがinfeasibleになることからも数値的に示唆される。

原論文の方はextreme rayという文脈で論じており、関係性があるらしい。

### Hopf–Rinow Theorem

文献:

https://en.wikipedia.org/wiki/Hopf%E2%80%93Rinow_theorem

![HopfRinowTheorem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/HopfRinowTheorem/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Hopf%E2%80%93Rinow_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

大分基礎的な定理。
ざっくり言えば、連結なリーマン多様体において、距離空間としての完備性や測地完備性と、閉有界集合のコンパクト性の同値性を述べ、任意の2点を結ぶ最短測地線の存在を保証する。
リーマン多様体上の最適化関連で出てくることもありそう。
Hadamard Manifoldの項で出てきたので記した。

### Inner and Outer Semicontinuity

文献:

https://en.wikipedia.org/wiki/Semi-continuity

![InnerAndOuterSemicontinuity_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/InnerAndOuterSemicontinuity/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Semi-continuity>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

[Hemicontinuity](https://en.wikipedia.org/wiki/Hemicontinuity)も参照のこと。

### Inverse Problem

文献:

https://ja.wikipedia.org/wiki/%E9%80%86%E5%95%8F%E9%A1%8C

![InverseProblem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/InverseProblem/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E9%80%86%E5%95%8F%E9%A1%8C>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://speakerdeck.com/ssakaue/gyakusaitekika-to-kikai-gakushuu?slide=6 (坂上さんの講演資料)

<!-- ![InverseProblem_orsj-2026f-symposium-Shinsaku-Sakaue](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/InverseProblem/orsj-2026f-symposium-Shinsaku-Sakaue.png) -->

> 逆最適化は観測解 $x^\mathrm{obs}$ の最適性を説明する目的関数パラメータ $\hat{c}$ を探す問題

解説:

逆問題というと非破壊検査や医療のイメージが強いが、逆最適化という逆問題の一種で最適化と繋がっている。

### Invex Function

文献:

https://en.wikipedia.org/wiki/Invex_function

![InvexFunction_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/InvexFunction/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Invex_function>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

書いてある通り、停留点の大域最適性に関する必要十分条件としてよく使われている。

### Itoh–Abe Method

文献:

https://www.sciencedirect.com/science/article/abs/pii/0021999188901325?fr=RR-2&ref=pdf_download&rr=a38d0469ffc3d427

(Itoh, T. and Abe, K., Hamiltonian-Conserving Discrete Canonical Equations Based on Variational Difference Quotients, Journal of Computational Physics, 1988. 提案論文。)
<br>

https://link.springer.com/article/10.1007/s10208-020-09489-2

(Riis, E. S., Ehrhardt, M. J., Quispel, G. R. W. and Schönlieb, C.-B., A Geometric Integration Approach to Nonsmooth, Nonconvex Optimisation, Foundations of Computational Mathematics, 22:1351–1394, 2022. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).)

![ItohAbeMethod_A-Geometric-Integration-Approach-to-Nonsmooth,-Nonconvex-Optimisation](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ItohAbeMethod/A-Geometric-Integration-Approach-to-Nonsmooth%2C-Nonconvex-Optimisation.png)

![ItohAbeMethod_A-Geometric-Integration-Approach-to-Nonsmooth,-Nonconvex-Optimisation-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ItohAbeMethod/A-Geometric-Integration-Approach-to-Nonsmooth%2C-Nonconvex-Optimisation-1.png)

![ItohAbeMethod_A-Geometric-Integration-Approach-to-Nonsmooth,-Nonconvex-Optimisation-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ItohAbeMethod/A-Geometric-Integration-Approach-to-Nonsmooth%2C-Nonconvex-Optimisation-2.png)

![ItohAbeMethod_A-Geometric-Integration-Approach-to-Nonsmooth,-Nonconvex-Optimisation-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ItohAbeMethod/A-Geometric-Integration-Approach-to-Nonsmooth%2C-Nonconvex-Optimisation-3.png)

解説:

勾配流などの文脈に近い。
考えている問題設定はZeroth Order Methodsに近いが、発想はかなり異なる。
もし次の反復点が見つかれば、それは絶対に関数値が減少している。
しかし、その次の反復点を見つけるのが、$n$ 個の等式を解くことを要求するので難しい。
あまり理解できていないが、Zeroth Order Methodsよりも優れている場合もありそう。

### John Ellipsoid

文献:

https://arxiv.org/pdf/2609.10888

(Sun, K., The Polarity Process for the Maximum-Volume Inscribed Ellipsoid Problem, arXiv:2609.10888, 2026.)
<br>

https://en.wikipedia.org/wiki/John_ellipsoid

![JohnEllipsoid_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/JohnEllipsoid/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/John_ellipsoid>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Lowner Ellipse.webm](<https://commons.wikimedia.org/wiki/File:Lowner_Ellipse.webm>) / Gpeyre / [CC BY-SA 4.0](<https://creativecommons.org/licenses/by-sa/4.0/>)。

解説:

以下のような整理が出来る。

| 凸体を含む最小体積の楕円体 | 凸体に含まれる最大体積の楕円体 |
| :---: | :---: |
| 最小体積楕円体 | 最大体積楕円体 |
| the minimal volume ellipsoid | the maximal volume ellipsoid |
| the Löwner ellipsoid | the John ellipsoid |
| the outer Löwner–John ellipsoid | the inner Löwner–John ellipsoid |

楕円体法などに応用がある。

[シュタイナーの内接楕円](https://ja.wikipedia.org/wiki/%E3%82%B7%E3%83%A5%E3%82%BF%E3%82%A4%E3%83%8A%E3%83%BC%E3%81%AE%E5%86%85%E6%8E%A5%E6%A5%95%E5%86%86)は最大体積楕円体の特殊ケースである。

### KL Property

文献:

https://doi.org/10.1007/s10107-011-0484-9

(Attouch, H., Bolte, J. and Svaiter, B. F., Convergence of Descent Methods for Semi-Algebraic and Tame Problems: Proximal Algorithms, Forward-Backward Splitting, and Regularized Gauss-Seidel Methods, Mathematical Programming, 2013.)

![KLProperty_Convergence-of-descent-methods-for-semi-algebraic-and-tame-problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/KLProperty/Convergence-of-descent-methods-for-semi-algebraic-and-tame-problems.png)

https://arxiv.org/abs/2605.02754v2

(Wu, H. and Xie, Y., Identifiability and Error Bounds: Metric and Geometric Perspectives, arXiv:2605.02754v2, 2026.)

![KLProperty_Identifiability-and-Error-Bounds-Metric-and-Geometric-Perspectives](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/KLProperty/Identifiability-and-Error-Bounds-Metric-and-Geometric-Perspectives.png)

解説:

KL Propertyは、臨界点の近傍で関数値の差と劣勾配の大きさをもとに、目的関数が過度に平坦になることを排除する性質。
非凸非平滑な場合の収束解析などに用いられる。
上の式(5.2)を KL inequality と呼ぶ。

諸々todo.

なお、

- KL propertyのKL = Kurdyka–Łojasiewicz
- KL divergenceのKL = Kullback–Leibler

なので、人違いに注意。

### Landau–Kolmogorov Inequality

文献:

https://en.wikipedia.org/wiki/Landau%E2%80%93Kolmogorov_inequality

https://mathworld.wolfram.com/Landau-KolmogorovConstants.html

https://onlinelibrary.wiley.com/doi/10.1002/mana.202300567

(Rainer, A. and Schindl, G., Interpolation of derivatives and ultradifferentiable regularity, Mathematische Nachrichten, 298(2):617–635, 2025.)

![LandauKolmogorovInequality_Interpolation-of-derivatives-and-ultradifferentiable-regularity](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/LandauKolmogorovInequality/Interpolation-of-derivatives-and-ultradifferentiable-regularity.png)

解説:

ランダウ–コルモゴロフと読む。
関数 $f \colon \mathbb{R}^n\to\mathbb{R}$ が $L_1$-smoothかつ $L_r$-smoothである、すなわち、$\nabla f$ が $L_1$-Lipschitz連続かつ $\nabla^r f$ が $L_r$-Lipschitz連続であるという設定を考える。
中間の $L_j$-smoothness ($j=2,\ldots,r-1$) を保証するのが、この不等式。

もし $f$ が $C^{r+1}$ 級であれば、$L_r$ を $f^{(r+1)}$ の上界で置き換えられるので簡単。

一方で、$f$ が $C^r$ 級だけだと、この議論を直接回避するためには、[少し強い結果](https://iopscience.iop.org/article/10.1070/SM1997v188n12ABEH000274) (DOI 10.1070/SM1997v188n12ABEH000274)が必要。

ただ、$f$ が $C^r$ 級で、かつ通常のLandau–Kolmogorov不等式だけを使う場合にも、以下のように導ける。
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

### Linear Minimization Oracle

文献:

https://arxiv.org/abs/2601.20443

(Takahashi, S., Adaptive Conditional Gradient Sliding: Projection-Free and Line-Search-Free Acceleration, arXiv:2601.20443, 2026.)
<br>

https://doi.org/10.1016/j.orl.2021.06.005

(Combettes, C. W. and Pokutta, S., Complexity of Linear Minimization and Projection on Some Sets, Operations Research Letters, 2021.)

<!-- ![LinearMinimizationOracle_Complexity-of-linear-minimization-and-projection-on-some-sets](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/LinearMinimizationOracle/Complexity-of-linear-minimization-and-projection-on-some-sets.png) -->

解説:

$\ell_p$-ball, Nuclear norm ball, Flow polytope, Birkhoff polytope, Permutahedronなどの集合 $\mathcal{C}$ に対して、基本的にlinear minimizationの方が射影より計算量が軽いとTable 1にまとめられている。

主にFrank–Wolfe法と関連して語られる。

### Locus

文献:

https://en.wikipedia.org/wiki/Locus_(mathematics)#History_and_philosophy

![Locus_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Locus/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Locus_(mathematics)#History_and_philosophy>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

和訳は単に[軌跡](https://ja.wikipedia.org/wiki/%E8%BB%8C%E8%B7%A1_(%E6%95%B0%E5%AD%A6))。

画像にあるように、Zero locusなどで零点集合を指すので、そういった用例を時々見かける。

### Luo–Tseng Error Bound

文献:

https://link.springer.com/article/10.1007/BF02096261

(Luo, Z.-Q. and Tseng, P., Error Bounds and Convergence Analysis of Feasible Descent Methods: A General Approach, Annals of Operations Research, 1993. 提案論文。)
<br>

https://arxiv.org/abs/1602.02915

(Li, G. and Pong, T. K., Calculus of the Exponent of Kurdyka-Łojasiewicz Inequality and Its Applications to Linear Convergence of First-Order Methods, arXiv:1602.02915, 2016.)

![LuoTsengErrorBound_Calculus-of-the-exponent-of-Kurdyka-Łojasiewicz-inequality-and-its-applications-to-linear-convergence-of-first-order-methods](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/LuoTsengErrorBound/Calculus-of-the-exponent-of-Kurdyka-%C5%81ojasiewicz-inequality-and-its-applications-to-linear-convergence-of-first-order-methods.png)

解説:

First-order error boundとも。

Error boundは、一般に $\mathrm{dist}(x, \mathcal{X}) \leq c r(x)$ などの形で記述される。
Luo–Tseng Error Boundでは、$\mathcal{X}$ を停留点集合とし、$r(x)$ として近接勾配法を1回適用したときの移動距離を用いている。
つまり、近接勾配法で殆ど動かなくなったとき、実際に停留点の近くにいることを保証している。

### Markov Decision Process

文献:

https://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AB%E3%82%B3%E3%83%95%E6%B1%BA%E5%AE%9A%E9%81%8E%E7%A8%8B

![MarkovDecisionProcess_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MarkovDecisionProcess/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AB%E3%82%B3%E3%83%95%E6%B1%BA%E5%AE%9A%E9%81%8E%E7%A8%8B>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Markov Decision Process.svg](<https://commons.wikimedia.org/wiki/File:Markov_Decision_Process.svg>) / waldoalvarez / [CC BY-SA 4.0](<https://creativecommons.org/licenses/by-sa/4.0/>)。

解説:

Markov Processの拡張。行動と報酬が追加されている。
いくつか定義があるようだが、Wikiでは以下の4つ組で定義されている:

- 状態空間S (システムや環境が取り得る状態の全体)
- 行動空間A (通常の状態遷移ではない。行動 $a \in A$ を取ると、次にどの状態へ遷移するか、という確率が変化する。行動と遷移は100%結びついている訳ではない)
- 遷移関数T (状態 $s_t$ で行動 $a_t$ を取った時に状態 $s_{t+1}$ に遷移するのは何%か? を定める)
- 報酬関数R (いくつか定義があるようだが、状態 $s_t$ で行動 $a_t$ を取った時の期待利得がいくらか。報酬は遷移先ごとに定まる定義もある)

基本的には動的計画法で解くが、線形計画法や混合整数線形計画法で解くこともあるらしく、こちらはより複雑な設定への対処や数学的な理解などが主目的のようである。

### Master Equation

文献:

https://ja.wikipedia.org/wiki/%E3%83%9E%E3%82%B9%E3%82%BF%E3%83%BC%E6%96%B9%E7%A8%8B%E5%BC%8F

![MasterEquation_Wiki-ja](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MasterEquation/Wiki-ja.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%9E%E3%82%B9%E3%82%BF%E3%83%BC%E6%96%B9%E7%A8%8B%E5%BC%8F>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://en.wikipedia.org/wiki/Master_equation

![MasterEquation_Wiki-en](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MasterEquation/Wiki-en.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Master_equation>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://arxiv.org/abs/2609.16524

(Li, M., Liu, X., Mou, C. and Wu, Z., Master Equations for Mean Field Game of Controls: A Unification of Weak Solution Notions, arXiv:2609.16524, 2026.)

解説:

どちらかというと制御の文脈。
連続版のマルコフ連鎖を記述していると捉えられる。

### Maximum Theorem

文献:

https://en.wikipedia.org/wiki/Maximum_theorem

![MaximumTheorem_Wiki-Statement](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MaximumTheorem/Wiki-Statement.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Maximum_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![MaximumTheorem_Wiki-Examples](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MaximumTheorem/Wiki-Examples.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Maximum_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![MaximumTheorem_Wiki-Image](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MaximumTheorem/Wiki-Image.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Maximum_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

(この $f^*(\theta)$ が連続というのが主張の一つ)
<br>

https://arxiv.org/abs/2608.25789

(Cotrina, J., Fierro, R. and López, R., Sequential Stability of the Value Function and the Solution Mapping in Berge's Maximum Theorem via Variational Convergence, arXiv:2608.25789, 2026.)

<!-- ![MaximumTheorem_Sequential-Stability-of-the-Value-Function-and-the-Solution-Mapping-in-Berge's-Maximum-Theorem-via-Variational-Convergence](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MaximumTheorem/Sequential-Stability-of-the-Value-Function-and-the-Solution-Mapping-in-Berge%27s-Maximum-Theorem-via-Variational-Convergence.png) -->

> Berge’s maximum theorem holds significant relevance in fields such as economic theory, optimal control, and optimization theory. For instance, in demand theory, it is concerned with an agent’s optimal consumption concerning prices and income, while in capital theory, with the optimal investment strategy based on the existing capital stock.

(本論文のSection 1より引用)

解説:

(Berge の) Maximum Theoremは、パラメータに依存する最適化問題について、最適値関数の連続性と最適解写像(各パラメータに最適解の集合を対応させる集合値写像)の上半連続性を保証する定理。
典型的には、目的関数が連続で、実行可能集合を与える対応が非空・コンパクト値かつ連続であることを仮定する。

各パラメータで最適解が一意なら解写像の連続性も得られるが、一般には連続な最適解の選択が存在するとは限らない。

### Minimax Theorem

文献:

https://en.wikipedia.org/wiki/Minimax_theorem

![MinimaxTheorem_Wiki-concave-convex-functions](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinimaxTheorem/Wiki-concave-convex-functions.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Minimax_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Saddle point.svg](<https://commons.wikimedia.org/wiki/File:Saddle_point.svg>) / Nicoguaro / [CC BY 3.0](<https://creativecommons.org/licenses/by/3.0/>)。

![MinimaxTheorem_Wiki-Sion's-minimax-theorem](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinimaxTheorem/Wiki-Sion%27s-minimax-theorem.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Minimax_theorem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

ゲーム理論が発端になっているらしい。

### Minkowski Functional

文献:

https://en.wikipedia.org/wiki/Minkowski_functional

![MinkowskiFunctional_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinkowskiFunctional/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Minkowski_functional>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Minkowski functional.svg](<https://commons.wikimedia.org/wiki/File:Minkowski_functional.svg>) / HB / [CC BY-SA 4.0](<https://creativecommons.org/licenses/by-sa/4.0/>)。

解説:

Gauge Functionとも。
$p_K(x) = \inf\{ r \in \mathbb{R} : r > 0 \text{ and } x \in r K \}$ が定義の本体。
$rK$ というのがややトリッキーだが、$\frac{1}{r} x \in K$ と考えると、何倍伸ばしても同じ集合に入っているか、という数の逆数と捉えられる。
[seminorm](https://en.wikipedia.org/wiki/Seminorm)と密接な関係。

### Minkowski–Weyl Theorem

文献:

https://link.springer.com/book/10.1007/978-3-642-02431-3

(Rockafellar, R. T. and Wets, R. J.-B., Variational Analysis, Springer, 1998. 3. Cones and Cosmic Closureにあたる。証明も長いが載っている。)

まず、以下がPolyhedralの定義。要は有限個の半空間の交わりで表せる集合。

![MinkowskiWeylTheorem_Variational-Analysis-polyhedral](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinkowskiWeylTheorem/Variational-Analysis-polyhedral.png)

(次に、以下がconの定義。凸包。)

![MinkowskiWeylTheorem_Variational-Analysis-con](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinkowskiWeylTheorem/Variational-Analysis-con.png)

(次に、以下がposの定義。正錐包。)

![MinkowskiWeylTheorem_Variational-Analysis-pos](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinkowskiWeylTheorem/Variational-Analysis-pos.png)

(以上より、主張が理解できる。それはそうという感じがしてくる。)

![MinkowskiWeylTheorem_Variational-Analysis](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MinkowskiWeylTheorem/Variational-Analysis.png)

解説:

[このサイト](https://people.inf.ethz.ch/fukudak/polyfaq/node14.html)の説明とは少し違ったように見えるが、揺れがあるのかも知れない。

[Stack Exchange](https://math.stackexchange.com/questions/1335176/what-is-the-weyl-minkowski-theorem)でも言及されている。

### Mixed Integer Programming

文献:

https://en.wikipedia.org/wiki/Integer_programming

解説:

混合整数計画。変数の一部に整数値を取るという制約を課し、残りの変数には連続値を許す最適化問題。非線形な目的関数を扱う場合もある。
目的関数と制約がともに線形なら、混合整数線形計画 (mixed integer linear programming, MILP) と呼ぶ。
代表的な解法には、整数条件を連続緩和した問題の解を用いて、効率的に整数値に関する場合分けを行う分枝限定法などがある。

### Morse Theory

文献:

https://en.wikipedia.org/wiki/Morse_theory

解説:

多様体の位相的性質を、その上の微分可能関数(の臨界点)を調べることで解析する理論。最適化ともそう遠くはない関係性を感じるが、詳細は不明。

### Motzkin's Transposition Theorem

文献:

https://epubs.siam.org/doi/10.1137/1030065

(Blair, C., Theory of Linear and Integer Programming (Alexander Schrijver), SIAM Review, 1988. Schrijver, A., Theory of Linear and Integer Programming, Wiley, 1986の書評。原著は以下の文献と形式的な差異があるが、証明まで載っている。ただし長い。)

<!-- ![Motzkin'sTranspositionTheorem_THEORY-OF-LINEAR-AND-INTEGER-PROGRAMMING](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Motzkin%27sTranspositionTheorem/THEORY-OF-LINEAR-AND-INTEGER-PROGRAMMING.png) -->

https://www.researchgate.net/publication/2628560_Motzkin's_Transposition_Theorem_And_The_Related_Theorems_Of_Farkas_Gordan_And_Stiemke

(Ben-Israel, A., Motzkin's Transposition Theorem, and the Related Theorems of Farkas, Gordan and Stiemke, Encyclopaedia of Mathematics, Supplement III, 2001.)

<!-- ![Motzkin'sTranspositionTheorem_MOTZKIN’S-TRANSPOSITION-THEOREM,-AND-THE-RELATED-THEOREMS-OF-FARKAS,-GORDAN-AND-STIEMKE-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Motzkin%27sTranspositionTheorem/MOTZKIN%E2%80%99S-TRANSPOSITION-THEOREM%2C-AND-THE-RELATED-THEOREMS-OF-FARKAS%2C-GORDAN-AND-STIEMKE-1.png)

![Motzkin'sTranspositionTheorem_MOTZKIN’S-TRANSPOSITION-THEOREM,-AND-THE-RELATED-THEOREMS-OF-FARKAS,-GORDAN-AND-STIEMKE-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Motzkin%27sTranspositionTheorem/MOTZKIN%E2%80%99S-TRANSPOSITION-THEOREM%2C-AND-THE-RELATED-THEOREMS-OF-FARKAS%2C-GORDAN-AND-STIEMKE-2.png) -->

https://www.ism.ac.jp/~mirai/sscoke/2026/

(松井知己先生による講義の演習問題にほぼ同内容の出題)

解説:

出典としてやや古いものしかないが、Farkasの補題などを統一的に導けるという点で優れた一般性を持つ主張。
ただし、この定理の証明自体にFarkasの補題が用いられている。

定理そのものの主張ではないが、[この論文](https://www.researchgate.net/publication/2628560_Motzkin's_Transposition_Theorem_And_The_Related_Theorems_Of_Farkas_Gordan_And_Stiemke)におけるいくつかの線形システムが、定理で扱っている形式、つまり(c)の形式である $Ax \leq b, Bx < c$ に帰着できるという点は、重要かつ面白い。

### Motzkin–Straus Formulation

文献:

https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/maxima-for-graphs-and-a-new-proof-of-a-theorem-of-turan/AC3CC45896B053B75C856F25829CA95C

(Motzkin, T. S. and Straus, E. G., Maxima for Graphs and a New Proof of a Theorem of Turán, Canadian Journal of Mathematics, 1965. ここでは載せないが、証明が載っている。そこそこ非自明で面白い。完全グラフの場合に帰着するのが要点っぽい。)
<br>

https://arxiv.org/pdf/1505.07077

(Belachew, M. T. and Gillis, N., Solving the Maximum Clique Problem with Symmetric Rank-One Nonnegative Matrix Approximation, arXiv:1505.07077, 2015.)

![MotzkinStrausFormulation_Solving-the-Maximum-Clique-Problem-with-Symmetric-Rank-One-Nonnegative-Matrix-Approximation](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MotzkinStrausFormulation/Solving-the-Maximum-Clique-Problem-with-Symmetric-Rank-One-Nonnegative-Matrix-Approximation.png)

解説:

グラフの最大クリーク問題に対する連続的な定式化。
$k$ 頂点の完全グラフがあるとき、その各頂点に $1/k$ の重みを割り振ると、目的関数値は
$$
\frac{1}{k}^2 \cdot 2 \cdot \binom{k}{2} = \frac{k-1}{k} = 1 - \frac{1}{k}
$$
となるので、大まかには理解出来る。

### Moving Balls Approximation

文献:

https://epubs.siam.org/doi/abs/10.1137/090763317

(Auslender, A., Shefi, R. and Teboulle, M., A Moving Balls Approximation Method for a Class of Smooth Constrained Minimization Problems, SIAM Journal on Optimization, 2010. 提案論文。)

![MovingBallsApproximation_A-Moving-Balls-Approximation-Method-for-a-Class-of-Smooth-Constrained-Minimization-Problems-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MovingBallsApproximation/A-Moving-Balls-Approximation-Method-for-a-Class-of-Smooth-Constrained-Minimization-Problems-1.png)

![MovingBallsApproximation_A-Moving-Balls-Approximation-Method-for-a-Class-of-Smooth-Constrained-Minimization-Problems-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MovingBallsApproximation/A-Moving-Balls-Approximation-Method-for-a-Class-of-Smooth-Constrained-Minimization-Problems-2.png)

![MovingBallsApproximation_A-Moving-Balls-Approximation-Method-for-a-Class-of-Smooth-Constrained-Minimization-Problems-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MovingBallsApproximation/A-Moving-Balls-Approximation-Method-for-a-Class-of-Smooth-Constrained-Minimization-Problems-3.png)

解説:

非線形制約を各反復点の周りで二次上界による球状の凸制約に近似し、簡単な部分問題を逐次解く。
反復ごとに球の中心・半径が変化するためmoving ballsと呼ばれ、元の制約の実行可能性を保ちやすいのが特徴。

### Nash Equilibrium Problem

文献:

https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1

![NashEquilibriumProblem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=237

(Boyd, S. and Vandenberghe, L., Convex Optimization, Cambridge University Press, 2004. Section 5.2.5: Mixed strategies for matrix gamesあたりなどがやや関連している)
<br>

https://palomar.home.ece.ust.hk/papers/2010/ScutariPalomaFacchineiPang_SPMag2010_VI.pdf

(Scutari, G., Palomar, D. P., Facchinei, F. and Pang, J.-S., Convex Optimization, Game Theory, and Variational Inequality Theory, IEEE Signal Processing Magazine, 27(3):35–49, 2010.)

![NashEquilibriumProblem_Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Convex-Optimization%2C-Game-Theory%2C-and-Variational-Inequality-Theory-1.png)

![NashEquilibriumProblem_Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Convex-Optimization%2C-Game-Theory%2C-and-Variational-Inequality-Theory-2.png)

解説:

ゲーム理論でなじみ深いナッシュ均衡。
意外に最適化と関わりがあり、変分不等式や鞍点問題などと密接に関係する。
上記の定式化では、各プレイヤーが他のプレイヤーの戦略を固定して、自分の目的関数を最小化する。
その最適性条件を全プレイヤーについて同時に満たす点が均衡となる。
適切な条件下で、その最適性条件をまとめて変分不等式として表せる。

### Newton–Schulz

文献:

https://en.wikipedia.org/wiki/Newton%27s_method#Multiplicative_inverses_of_numbers_and_power_series

![NewtonSchulz_Wiki-Newton's-method](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NewtonSchulz/Wiki-Newton%27s-method.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Newton%27s_method#Multiplicative_inverses_of_numbers_and_power_series>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://en.wikipedia.org/wiki/Matrix_sign_function#Newton%E2%80%93Schulz_iteration

![NewtonSchulz_Wiki-Matrix-sign-function](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NewtonSchulz/Wiki-Matrix-sign-function.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Matrix_sign_function#Newton%E2%80%93Schulz_iteration>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

Newton–Schulz法は、大雑把には行列向けのNewton法で、適切な条件の下で二次収束するのが偉い。
具体例として、行列符号関数の計算にも用いられる。

### Neyman–Pearson Classification

文献:

https://www.science.org/doi/10.1126/sciadv.aao1659

(Tong, X., Feng, Y. and Li, J. J., Neyman-Pearson Classification Algorithms and NP Receiver Operating Characteristics, Science Advances, 2018.)

![NeymanPearsonClassification_Neyman--Pearson-classification-algorithms-and-NP-receiver-operating-characteristics](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NeymanPearsonClassification/Neyman--Pearson-classification-algorithms-and-NP-receiver-operating-characteristics.png)

![NeymanPearsonClassification_Neyman--Pearson-classification-algorithms-and-NP-receiver-operating-characteristics-Fig1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NeymanPearsonClassification/Neyman--Pearson-classification-algorithms-and-NP-receiver-operating-characteristics-Fig1.png)

解説:

[第一種の過誤(偽陽性)](https://ja.wikipedia.org/wiki/%E7%AC%AC%E4%B8%80%E7%A8%AE%E9%81%8E%E8%AA%A4%E3%81%A8%E7%AC%AC%E4%BA%8C%E7%A8%AE%E9%81%8E%E8%AA%A4)を確実に抑えながら、第二種の過誤(偽陰性)を最小化する。
[deterministic nonlinearly constrained optimization](https://arxiv.org/pdf/2608.27676)の応用例として挙げられていた。

### Optimal Transport

文献:

https://en.wikipedia.org/wiki/Transportation_theory_(mathematics)

https://www.kspub.co.jp/book/detail/5305140.html

(佐藤竜馬『最適輸送の理論とアルゴリズム』、講談社、2023年、機械学習プロフェッショナルシリーズ)
<br>

https://speakerdeck.com/joisino/ji-jie-xue-xi-nimou-bu-ta-miip-mutameno-zui-shi-shu-song-noli-lun-toarugorizumu

(佐藤竜馬さんのスライド)

解説:

最適輸送。一方の分布を他方へ移すときの輸送費用を最小化する。上記のスライドなどが非常に詳しい。

分布ロバスト最適化(DRO)やMean-field optimizationなどで、最適化との関わりが深い応用がある。

WassersteinDROの節などを参照のこと。

### Ordinal Regression

文献:

https://arxiv.org/abs/2608.06881

(Barbati, M. and Greco, S., Preference-Based Estimation of Achievement Scalarising Function Parameters via Ordinal Regression, arXiv:2608.06881, 2026.)
<br>

https://en.wikipedia.org/wiki/Ordinal_regression

![OrdinalRegression_Wiki-Abstract](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/OrdinalRegression/Wiki-Abstract.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Ordinal_regression>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![OrdinalRegression_Wiki-Linear-models-for-ordinal-regression](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/OrdinalRegression/Wiki-Linear-models-for-ordinal-regression.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Ordinal_regression>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

順序回帰は順序はあるものの間隔を数量化できない目的変数と、説明変数との関係をモデル化する回帰手法である。
アンケート、疾患の重症度、信用格付けなどの予測に用いられる。

### Osgood's Example

文献:

https://www.jstor.org/stable/1988823?seq=1

(Osgood, W. F., On Functions of Several Complex Variables, Transactions of the American Mathematical Society, 17(1):1–8, 1916.)
<br>

https://en.wikipedia.org/wiki/Subanalytic_set

解説:

前提として、いくつかの集合の分類を整理する。詳しくはWikiなどを参照。

| | 等式のみ | 等式・不等式の有限ブール結合 | 相対コンパクトな半解析集合の射影 |
| --- | --- | --- | --- |
| **多項式(大域的)** | algebraic(代数的) | semialgebraic(半代数的) | — |
| **実解析関数(局所的)** | analytic(実解析) | semianalytic(半解析) | subanalytic(部分解析) |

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

### Polyak Inequality

文献:

https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality

![PolyakInequality_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PolyakInequality/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

一般的にはPL不等式と呼ばれる。
Łojasiewicz inequalityの特殊ケースとして解釈出来る。

### Prioritized Constraints

文献:

https://www.sciencedirect.com/science/article/pii/S1474667017571554

(Vada, J. et al., Infeasibility Handling in Linear MPC Subject to Prioritized Constraints, IFAC Proceedings Volumes, 1999. 提案論文。)
<br>

https://www.sciencedirect.com/science/article/pii/S0005109801001431

(Vada, J. et al., Linear MPC with Optimal Prioritized Infeasibility Handling: Application, Computational Issues and Stability, Automatica, 2001.)

![PrioritizedConstraints_Linear-MPC-with-optimal-prioritized-infeasibility-handling](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PrioritizedConstraints/Linear-MPC-with-optimal-prioritized-infeasibility-handling.png)

解説:

[優先制約](https://www.jstage.jst.go.jp/article/jacc/66/0/66_638/_pdf/-char/ja)とも呼ばれているようである。
実務寄りの要求から考えられている設定だと思われる。
そもそも制約が破られる前提でモデリングされていると思われ、通常の意味の制約とは性質が異なる。

### Proximal Gradient

文献:

https://en.wikipedia.org/wiki/Proximal_gradient_methods_for_learning

https://doi.org/10.1137/1.9781611974997

(Beck, A., First-Order Methods in Optimization, SIAM, 2017. Chapter 10: The Proximal Gradient Method)
<br>

https://qiita.com/hari64/items/f05fea3f9142826c1031

(私の記事)

解説:

日本語では近接勾配。微分可能な凸関数 $f$ と、非滑らかでもよい閉凸関数 $g$ の和を最小化するとき、適切なステップサイズ $\lambda>0$ に対して

$$
x_{k+1}=\operatorname{prox}_{\lambda g}\bigl(x_k-\lambda\nabla f(x_k)\bigr)
$$

と更新する。詳しくは[私の記事](https://qiita.com/hari64/items/f05fea3f9142826c1031)などを見て下さい。

### Proximal Point Algorithm

文献:

https://stanford.edu/~boyd/papers/pdf/prox_algs.pdf

(Parikh, N. and Boyd, S., Proximal Algorithms, Foundations and Trends in Optimization, 2014.)
<br>

https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ProximalGradientMethod.html

解説:

近接点法。凸関数 $f$ の近接作用素が計算できるとき、以下の反復で $f$ の最小化を行う:

$$
x_{k+1}=\mathop{\mathrm{prox}}_{\lambda_k f}(x_k) =\mathop{\mathrm{argmin}}_x
\left\{f(x)+\frac{1}{2\lambda_k}\|x-x_k\|^2\right\}, \qquad \lambda_k>0.
$$

$f$ が微分可能な場合、$x_{k+1} = x_k-\lambda_k\nabla f(x_{k+1})$ という陰的な更新になる。

Proximal Gradient Descentは、$f+g$ に対して、

$$
x_{k+1}=\mathop{\mathrm{prox}}_{\lambda_k g}(x_k-\lambda_k\nabla f(x_k)), \qquad \lambda_k>0.
$$

としていたので、それと比べると分かりやすい。近接勾配法で滑らかな項を0にした場合にあたる。

### Prune and Search

文献:

https://en.wikipedia.org/wiki/Prune_and_search

https://qiita.com/zhidao/items/48c07500d8cde00ba4a1

解説:

制約数に対して線形時間のLPソルバー。ただし、固定低次元に限る。MegiddoとDyerの名を冠することが多い。

IEEEの[Low-dimensional linear programming with violations](https://ieeexplore.ieee.org/document/1181981)という論文では、次のように記述されている。

> Megiddo (1984) and Dyer (1984) showed that linear programming in 2 and 3 dimensions (and subsequently, any constant number of dimensions) can be solved in linear time.

2次元ということで、パッと凸包が思い出されるが、あれは未整列な $n$ 点が与えられたときに $\mathcal{O}(n \log n)$ かかっていた。これはそういう手法とは異なり、名前の通り、理論保証付きの枝刈りをしていって、重要な制約だけを残していくことに本質がある。面白い。

### PTAS

文献:

https://en.wikipedia.org/wiki/Polynomial-time_approximation_scheme

https://ja.wikipedia.org/wiki/%E5%A4%9A%E9%A0%85%E5%BC%8F%E6%99%82%E9%96%93%E8%BF%91%E4%BC%BC%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0

![PTAS_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E5%A4%9A%E9%A0%85%E5%BC%8F%E6%99%82%E9%96%93%E8%BF%91%E4%BC%BC%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://dl.acm.org/doi/10.1145/290179.290180

(Arora, S., Polynomial Time Approximation Schemes for Euclidean Traveling Salesman and Other Geometric Problems, Journal of the ACM, 45(5):753–782, 1998.)

![PTAS_Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems.png)

![PTAS_Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2.png)

解説:

多項式時間近似スキーム(Polynomial-Time Approximation Scheme)。近似アルゴリズムの一種。

Wikiの説明の通りで、最小化問題の場合、任意の $\epsilon > 0$ に対して、近似比 $1 + \epsilon$ の近似解を多項式時間で求めるアルゴリズムが存在することをいう。

ただし、PTASは、問題の大きさ $n$ の多項式時間であることが必須だが、その指数に $\epsilon$ が含まれてもよい。なので、$\mathcal{O}(n^{1/\epsilon})$ などでも許される。

1998年と大分古典的な結果だが、固定次元のユークリッド距離における巡回セールスマン問題は、PTASを持つ。上の引用では、空間を四分木のように分割し、各境界を横切る回数と位置を制限することで、動的計画法で扱う状態数を抑えている。近似誤差と次元を固定すれば、この状態数を抑えた探索が入力サイズの多項式時間で行える。

### Quasar Convexity

文献:

https://www.jmlr.org/papers/v19/16-465.html

(Hardt, M., Ma, T. and Recht, B., Gradient Descent Learns Linear Dynamical Systems, JMLR, 19(29):1–44, 2018. © 2018 Moritz Hardt, Tengyu Ma, and Benjamin Recht, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Definition 2.1など)

![QuasarConvexity_Gradient-Descent-Learns-Linear-Dynamical-Systems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/QuasarConvexity/Gradient-Descent-Learns-Linear-Dynamical-Systems.png)

https://proceedings.mlr.press/v125/hinder20a.html

(Hinder, O., Sidford, A. and Sohoni, N., Near-Optimal Methods for Minimizing Star-Convex Functions and Beyond, PMLR, 125:1894–1938, 2020.)

![QuasarConvexity_Near-Optimal-Methods-for-Minimizing-Star-Convex-Functions-and-Beyond](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/QuasarConvexity/Near-Optimal-Methods-for-Minimizing-Star-Convex-Functions-and-Beyond.png)

https://ja.wikipedia.org/wiki/%E3%82%AF%E3%82%A8%E3%83%BC%E3%82%B5%E3%83%BC

(天文学的なquasar)

解説:

Quasarとは天文学の用語で、準恒星状(quasi-stellar)の短縮形であり、準星と訳される。よって、準星凸性と訳せる。

これはweak quasi-convexity (弱準凸性)と同値な概念であり、命名が悪いということで再命名されているようである。

星型凸性の緩和とも言える概念になっているので、star-convexityも参照のこと。

### Quasiconvex

文献:

https://en.wikipedia.org/wiki/Quasiconvex_function

![Quasiconvex_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Quasiconvex/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Quasiconvex_function>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Quasiconvex function.png](<https://commons.wikimedia.org/wiki/File:Quasiconvex_function.png>) / Oleg Alexandrov / Public domain。 画像: [Nonquasiconvex function.png](<https://commons.wikimedia.org/wiki/File:Nonquasiconvex_function.png>) / Oleg Alexandrov / Public domain。

解説:

[準凸関数](https://ja.wikipedia.org/wiki/%E6%BA%96%E5%87%B8%E9%96%A2%E6%95%B0)とも。任意の劣位集合が凸関数であること。

同値な定義として、任意の $x, y \in S$ および $\lambda \in [0, 1]$ に対して、

$$
f(\lambda x + (1 - \lambda) y) \leq \max(f(x), f(y))
$$

が成り立つこと。

先のWiki画像で言えば、右上の $\sqrt{\lvert x \rvert}$ みたいなグラフは準凸関数であるが、右下の4次関数みたいなグラフは、谷底同士の2点を結ぶと、中央の山が上に出てくるので、準凸関数ではない。

狭義準凸関数(strictly quasiconvex function)は、$\leq$ の代わりに $<$ を使う。

### R-Convergence

文献:

https://en.wikipedia.org/wiki/Rate_of_convergence

解説:

Q-convergenceよりも緩くて扱いやすい収束の概念。

数列 $x_k\to L$ の誤差を $e_k = \| x_k - L \|$ とする。

Q-convergence(Quotient convergence): $\lim_{k\to\infty} e_{k+1} / e_k^q = \mu$

例えば $q=1$、$0<\mu<1$ なら Q-linear convergence(Q線形収束)。

R-convergence(Root convergence): $e_k\leq\varepsilon_k$ (ただし、$\varepsilon_k$ は Q-convergence する数列)

例えば、R-linear convergenceなら、$\varepsilon_k$ も Q-linear convergence する必要があり、その$k$-th rootを考えると $\limsup_{k\to\infty} e_k^{1/k} \leq \mu < 1$ となる。これがRの由来。

具体例として、$x_k=4^{-\lfloor k/2\rfloor}$、すなわち、$1$, $1$, $\frac14$, $\frac14$, $\frac1{16}$, $\frac1{16}$, $\ldots$ を考えると、Q線形収束しないが、R線形収束する。

### Rademacher Complexity

文献:

https://en.wikipedia.org/wiki/Rademacher_complexity

https://en.wikipedia.org/wiki/Rademacher_distribution

解説:

$\Pr(\sigma=1)=\Pr(\sigma=-1)=\frac{1}{2}$ を満たす確率変数 $\sigma$ をラデマッハ確率変数という。

独立同分布の標本 $X_1,\ldots,X_n$ と、標本とは独立なラデマッハ確率変数 $\sigma_1,\ldots,\sigma_n$ (互いに独立) を取り、

$$
\mathfrak{R}_n(\mathcal H)
\coloneqq \mathbb E\left[\sup_{h\in\mathcal H}
\frac1n\sum_{i=1}^n\sigma_i h(X_i)\right]
$$

を関数族 $\mathcal H$ のRademacher複雑度という。

二値関数族 $\mathcal{H}\subseteq\{-1,+1\}^{\mathcal{X}}$ の[VC次元](#vc-dimension)を $d<\infty$ とすると、標本サイズ $n$ に対するRademacher複雑度は次を満たす。

$$
\mathfrak{R}_n(\mathcal{H})=\mathcal{O}\left(\sqrt{\frac{d}{n}}\right)
$$

諸々todo.

### Rademacher's Theorem

文献:

https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%BC%E3%83%87%E3%83%9E%E3%83%83%E3%83%98%E3%83%AB%E3%81%AE%E5%AE%9A%E7%90%86

http://www.math.jyu.fi/research/reports/rep100.pdf

(Heinonen, J., Lectures on Lipschitz Analysis, University of Jyväskylä, 2005.)

![Rademacher'sTheorem_Lectures-on-Lipschitz-Analysis](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Rademacher%27sTheorem/Lectures-on-Lipschitz-Analysis.png)

解説:

$U\subseteq\mathbb R^n$ を開集合とする。関数 $f\colon U\to\mathbb R^m$ がリプシッツ連続であるとき、$U$ の殆ど至る点でフレシェ微分可能。

### Radon's Theorem

文献:

https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%89%E3%83%B3%E3%81%AE%E5%AE%9A%E7%90%86

![Radon'sTheorem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Radon%27sTheorem/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%89%E3%83%B3%E3%81%AE%E5%AE%9A%E7%90%86>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Radon coefficients.svg](<https://commons.wikimedia.org/wiki/File:Radon_coefficients.svg>) / David Eppstein / Public domain。

![Radon'sTheorem_Wiki-Proof](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Radon%27sTheorem/Wiki-Proof.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%89%E3%83%B3%E3%81%AE%E5%AE%9A%E7%90%86>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

Radon–Nikodym Derivativeで知られる[Radon](https://ja.wikipedia.org/wiki/%E3%83%A8%E3%83%8F%E3%83%B3%E3%83%BB%E3%83%A9%E3%83%89%E3%83%B3)さんの見つけた定理。
凸集合に関する基本的な性質の一つ。

[凸解析―理論と応用](https://www.maruzen-publishing.co.jp/book/b10123316.html)という本の8ページにも記載がある。

### Radon–Nikodym Derivative

文献:

https://arxiv.org/abs/2607.26562

(Hamaguchi, H., Hikima, Y., Sawada, H. and Takeda, A., Adaptive Gradient-Based Methods for a Broader Class of Optimization Problems under Performative Prediction, arXiv:2607.26562, 2026. 我々の論文)

![RadonNikodymDerivative_Adaptive-Gradient-Based-Methods-for-a-Broader-Class-of-Optimization-Problems-under-Performative-Prediction-Sec2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/RadonNikodymDerivative/Adaptive-Gradient-Based-Methods-for-a-Broader-Class-of-Optimization-Problems-under-Performative-Prediction-Sec2.png)

![RadonNikodymDerivative_Adaptive-Gradient-Based-Methods-for-a-Broader-Class-of-Optimization-Problems-under-Performative-Prediction-Appendix](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/RadonNikodymDerivative/Adaptive-Gradient-Based-Methods-for-a-Broader-Class-of-Optimization-Problems-under-Performative-Prediction-Appendix.png)

https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%89%E3%83%B3%EF%BC%9D%E3%83%8B%E3%82%B3%E3%83%87%E3%82%A3%E3%83%A0%E3%81%AE%E5%AE%9A%E7%90%86

![RadonNikodymDerivative_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/RadonNikodymDerivative/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%A9%E3%83%89%E3%83%B3%EF%BC%9D%E3%83%8B%E3%82%B3%E3%83%87%E3%82%A3%E3%83%A0%E3%81%AE%E5%AE%9A%E7%90%86>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

以下の解説が具体例を用いた説明をしており、非常に参考になる(通常のサイコロを振る際の確率測度 $P$ と、456賽を振る際の確率測度 $Q$ の関係を考えている)。

https://peng225.hatenablog.com/entry/2025/04/04/124548

ただし、少なくとも最適化の文脈でRadon–Nikodym derivativeを用いる際、確率密度関数や確率質量関数を定義することが多いと思っているので、その点はやや注意が必要。離散分布の場合、確率変数 $X$ の分布を $P_X$ とし、状態空間上の数え上げ測度(counting measure)を $\\\#$ とすると、$p_X(x)=\frac{\mathrm{d}P_X}{\mathrm{d}\\\#}(x)$ と定義できる。
連続分布かつその分布がLebesgue測度に対して絶対連続な場合には、基準測度としてLebesgue測度を用いる。
<!-- to LLM: ここの $\\\#$ を直すな。これは意図的。 -->

この間とある飲み会に行って、機械学習系の会議に出した最適化の論文(上記)で、Radon–Nikodym derivativeを持ち出したという話を友人にしたら、査読者が困っちゃうよと言われました。現に私があんまり分からなくなっているので、そうかも知れません。

### ResNet

文献:

https://arxiv.org/pdf/1811.12231

(Geirhos, R., Rubisch, P., Michaelis, C., Bethge, M., Wichmann, F. A. and Brendel, W., ImageNet-Trained CNNs Are Biased Towards Texture; Increasing Shape Bias Improves Accuracy and Robustness, arXiv:1811.12231, 2018.)

<!-- ![ResNet_IMAGENET-TRAINED-CNNS-ARE-BIASED-TOWARDS-TEXTURE](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ResNet/IMAGENET-TRAINED-CNNS-ARE-BIASED-TOWARDS-TEXTURE.png) -->

![ResNet_IMAGENET-TRAINED-CNNS-ARE-BIASED-TOWARDS-TEXTURE-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ResNet/IMAGENET-TRAINED-CNNS-ARE-BIASED-TOWARDS-TEXTURE-2.png)

https://ja.wikipedia.org/wiki/%E6%AE%8B%E5%B7%AE%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF

![ResNet_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/ResNet/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E6%AE%8B%E5%B7%AE%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

現代では古典的手法なのかも知れない。
2018年には、ImageNetで学習したCNN(ResNet-50を含む)が、大域的な形状よりも局所的な情報(texture)に引っ張られやすい傾向が指摘されている。

### Rockafellar's Cyclic Monotonicity Theorem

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

### Saddle-Point Problem

文献:

https://en.wikipedia.org/wiki/Saddle_point

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf

(Boyd, S. and Vandenberghe, L., Convex Optimization, Cambridge University Press, 2004.)

![SaddlePointProblem_Convex-Optimization](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SaddlePointProblem/Convex-Optimization.png)

解説:

日本語では鞍点問題で、ここではmin-max問題における鞍点を扱う。鞍点とは要するに以下のような点のこと。

![SaddlePointProblem_Saddle-Point](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SaddlePointProblem/Saddle-Point.png)

上記教科書の定義を満たす鞍点が存在するとき、

$$
\sup_{z\in Z}\inf_{w\in W}f(w,z)=\inf_{w\in W}\sup_{z\in Z}f(w,z)
$$

が成立しており、いかにもmin-max問題っぽい雰囲気を感じられる。
そして、zero-sum gameのような設定を考えると、互いに相手の戦略に対して最適戦略を選択した結果が鞍点になり、Nash均衡などとの結びつきも理解できる。

### Satisfiability Modulo Theories

文献:

https://ja.wikipedia.org/wiki/%E5%85%85%E8%B6%B3%E5%8F%AF%E8%83%BD%E6%80%A7%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%AD%E7%90%86%E8%AB%96

![SatisfiabilityModuloTheories_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SatisfiabilityModuloTheories/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E5%85%85%E8%B6%B3%E5%8F%AF%E8%83%BD%E6%80%A7%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%AD%E7%90%86%E8%AB%96>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

Moduloというのがややこしいが、剰余の意味ではなく、理論を考慮した充足可能性判定くらいの意味か。
真偽のみを扱うSATに比べて、整数や実数なども扱えるSMTは表現能力が高い。
Leanなどの定理証明支援系と比べると、表現能力は劣るが、探索能力は高い。

### Semismooth Newton Method

文献:

https://epubs.siam.org/doi/10.1137/1.9781611970692

(Ulbrich, M., Semismooth Newton Methods for Variational Inequalities and Constrained Optimization Problems in Function Spaces, SIAM, 2011.)

解説:

todo.

### Semismoothness

文献:

https://doi.org/10.1007/BF01581275

(Qi, L. and Sun, J., A Nonsmooth Version of Newton's Method, Mathematical Programming, 1993.)
<br>

https://www.polyu.edu.hk/ama/profile/dfsun/files/A%20QUADRATICALLY%20CONVERGENT%20NEWTON%20METHOD%20FOR_published.pdf

(Qi, H. and Sun, D., A Quadratically Convergent Newton Method for Computing the Nearest Correlation Matrix, SIAM Journal on Matrix Analysis and Applications, 2006.)
<br>

https://www.polyu.edu.hk/ama/profile/dfsun/files/qsreview1.pdf#page=3

(Qi, L. and Sun, D., A Survey of Some Nonsmooth Equations and Smoothing Newton Methods, 1998.)

解説:

局所Lipschitz連続な $F\colon\mathbb R^n\to\mathbb R^m$ が $x$ でsemismoothであるとは、そこで任意の方向に方向微分可能であり、

$$
F(x+h)-F(x)-Vh=o(\|h\|)\quad(h\to 0)
$$

が任意の $V\in\partial_C F(x+h)$ に対して成立すること。
(ただし、$\partial_C F(x)$ は[generalized Jacobian](#generalized-jacobian)を表す。)
右辺を $\mathcal{O}(\|h\|^2)$ にできるとき、strongly semismoothという。

Semismooth Newton法では、適切な正則性の下、$F$ が解で微分可能でなくても、semismoothなら局所超一次収束、strongly semismoothなら局所二次収束する。

![Semismoothness_Semismooth-Newton](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Semismoothness/Semismooth-Newton.png)

(上図は $f(x)=a(x)(|x|-\log(1+|x|))$ の最小化にNewton法を適用したもの。ただし、$a(x)$ は $x<0$ なら $3/2$、それ以外では $1$ とした。)

諸々todo.

### Set-Valued Function

文献:

https://en.wikipedia.org/wiki/Set-valued_function

![SetValuedFunction_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SetValuedFunction/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Set-valued_function>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Multivalued function.svg](<https://commons.wikimedia.org/wiki/File:Multivalued_function.svg>) / Schapel / Public domain。

https://books.google.com.pa/books?id=tiBtC4GmuKcC

(Wriggers, P. and Panagiotopoulos, P. (eds.), New Developments in Contact Problems, Springer, 1999.)

![SetValuedFunction_New-Developments-in-Contact-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SetValuedFunction/New-Developments-in-Contact-Problems.png)

解説:

Set-valued functionはcorrespondenceとも呼ばれる。

また、これらの語が一体何を意図しているのかは、読んでいる文章の文脈を非常に注意深く読む必要がある。

まず、多価関数なども含めて、いわゆる関数らしきものをまとめて指せる一番広い用語は[二項関係](https://ja.wikipedia.org/wiki/%E4%BA%8C%E9%A0%85%E9%96%A2%E4%BF%82)と言える。

あくまでWikipediaの記述に従うと、二項関係のうち、

- 左全域的なだけなら広義の「対応」
- 左全域的かつ右全域的なら狭義の「対応」
- 左全域的かつ右一意的なら「関数」(「関数関係」「写像」とも)

と呼ばれているようである(ここも文献に応じて揺れがあるので、注意が必要である、対応において空集合を割り当てることを許す場合は左全域的ですらない)。

さて、ここで $X$ と $Y$ を集合とし、その間の二項関係 $f$ を考える。
もし、$x \in X$ に対して複数の $y \in Y$ が対応する場合、一見すると右一意性が失われている。
しかし、もし $x \in X$ に対して、$Y$ の部分集合 $f(x) \subseteq Y$ が対応する、と考えると、右一意性は失われていない(つまり、終域の解釈が異なる)。
よって、広義の「対応」と呼ぶべきか、「関数」と呼ぶべきかは、かなり注意深い議論が必要になる。

ここでは誤りを避けるために、これ以上の議論には踏み込まない。

### Sinkhorn–Knopp Algorithm

文献:

https://en.wikipedia.org/wiki/Sinkhorn%27s_theorem

https://epubs.siam.org/doi/10.1137/060659624

(Knight, P. A., The Sinkhorn–Knopp Algorithm: Convergence and Applications, SIAM Journal on Matrix Analysis and Applications, 2008.)

解説:

全成分が正の正方行列に対し、行の正規化と列の正規化を交互に繰り返すことで、二重確率行列(すべての行和と列和が1)へと収束させる反復アルゴリズム。ゼロ成分を許す一般の非負行列には、追加の条件が必要となる。

preconditionerなどとの関連がある? (todo) <!-- 12/14のleoの発表 -->

### Star Convexity

文献:

https://link.springer.com/article/10.1007/s10107-006-0706-8

(Nesterov, Y. and Polyak, B. T., Cubic Regularization of Newton Method and Its Global Performance, Mathematical Programming, 2006. 星型凸性の提案論文、Section 4.1 の Definition 1。)
<br>

https://en.wikipedia.org/wiki/Star_domain

(領域としての星型凸性。ここで扱うのは関数としての星型凸性だが、密接な関係がある。)

![StarConvexity_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/StarConvexity/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Star_domain>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Star domain.svg](<https://commons.wikimedia.org/wiki/File:Star_domain.svg>) / Cbuckley / [CC0 1.0](<https://creativecommons.org/publicdomain/zero/1.0/>)。 画像: [Annulus.svg](<https://commons.wikimedia.org/wiki/File:Annulus.svg>) / Nandhp / [Public domain (著作者による権利放棄)](<https://commons.wikimedia.org/wiki/Template:PD-self>)。

解説:

大域最適解の集合 $X^\star$ が非空で、任意の $x^\star \in X^\star$ と任意の $x \in X$ について、それらを結んだ線分上で凸性が成立する、つまり、

$$
f(\alpha x^\star + (1 - \alpha) x) \leq \alpha f(x^\star) + (1 - \alpha) f(x), \quad \forall \alpha \in [0, 1]
$$

となる。

関数としての星型凸性は、任意の大域最小点 $x^\star$ について、そのepigraphが $(x^\star,f(x^\star))$ を中心として星型になることと同値。epigraphがどこかの点を中心として星型になる、という条件だけでは不十分である。

ただし、劣位集合についての星型凸性とは同値ではないので、注意が必要。$\sqrt{\lvert x \rvert}$ などが具体例。

### Streaming Algorithm

文献:

https://en.wikipedia.org/wiki/Streaming_algorithm

https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm

解説:

ストリーミングアルゴリズム。
順に到着する大量のデータを、全体を保存せず、限られた記憶量で処理する。
通常は一回、あるいは少数回の走査で、最後に必要な統計量などを出力する。

例えば平均値を求める場合、総和と件数だけを保持すればよい。
競プロ文脈だと、[Boyer–Moore majority vote algorithm](https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm)が有名かも(主観)。

### Sturm's Theorem

文献:

https://izumi-math.jp/F_Yasuda/71_1_yasuda.pdf

(安田富久一「解の個数 (Sturm 問題)」、第71回数学教育実践研究会、2009年)
<br>

https://ja.wikipedia.org/wiki/%E3%82%B9%E3%83%84%E3%83%AB%E3%83%A0%E3%81%AE%E5%AE%9A%E7%90%86

![Sturm'sTheorem_Wiki-Theorem](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Sturm%27sTheorem/Wiki-Theorem.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%82%B9%E3%83%84%E3%83%AB%E3%83%A0%E3%81%AE%E5%AE%9A%E7%90%86>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![Sturm'sTheorem_Wiki-Method](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Sturm%27sTheorem/Wiki-Method.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%82%B9%E3%83%84%E3%83%AB%E3%83%A0%E3%81%AE%E5%AE%9A%E7%90%86>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://www.fit.ac.jp/~h-takeda/conf/files/2015/yotsutani/02.pdf

(「フーリエの定理とスツルムの定理」、2015年)

<!-- ![Sturm'sTheorem_HiroshiTakeda-Slide](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/Sturm%27sTheorem/HiroshiTakeda-Slide.png) -->

解説:

大雑把に言えば、ユークリッドの互除法を使えば、ある区間内の多項式の実根の個数を数えることが出来るというもの。
Newton法などに応用がある。

この話をしてくれた研究者は、大域最適化に関する研究をしている方だったはずですが、どのような関連があるのかは深くまで理解していません。

### Submodular Function

文献:

https://ja.wikipedia.org/wiki/%E5%8A%A3%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%A9%E9%96%A2%E6%95%B0

![SubmodularFunction_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SubmodularFunction/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E5%8A%A3%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%A9%E9%96%A2%E6%95%B0>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://tasusu.hatenablog.com/entry/2015/12/01/000608

(プリキュアで学ぶ劣モジュラ関数、ふざけたタイトルだが、めちゃくちゃ有名)

解説:

劣モジュラ関数は、離散版の凸関数とも言われる。
グラフのカット関数、行列の列の部分集合に対する階数関数、Shannonのエントロピー関数などが具体例。

劣モジュラ関数最小化問題も考えられて、最小カット問題が代表例。
解法としては、楕円体法を用いた多項式時間アルゴリズムや組合せ的解法、切除平面法を用いた解法などが知られている。

以上は、資料へのリンクは存在しないものの、MATCHA第2回研究会における水谷隆平さんの講演資料を参照させて頂いた。

### Ursescu Theorem

文献:

https://en.wikipedia.org/wiki/Ursescu_theorem

解説:

難しい。set-valued mapの話。
将来的に追記予定。

### Variational Inequality

文献:

https://en.wikipedia.org/wiki/Variational_inequality

https://www.kurims.kyoto-u.ac.jp/coss/coss2019/hayashi-lecture1.pdf

(林俊介「変分不等式問題と相補性問題の(基礎)理論とその周辺」、組合せ最適化セミナー、2019年)
<br>

https://doi.org/10.1007/b97543

(Facchinei, F. and Pang, J.-S., Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I, Springer, 2003.)

![VariationalInequality_Variational-Inequality-Natural-Map](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/VariationalInequality/Variational-Inequality-Natural-Map.png)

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

### VC Dimension

文献:

https://en.wikipedia.org/wiki/Vapnik%E2%80%93Chervonenkis_dimension

https://qiita.com/fuyu_quant/items/f94c51a00630deff2a80

https://www.kspub.co.jp/book/detail/1529052.html

(金森敬文『統計的学習理論』、講談社、2015年、機械学習プロフェッショナルシリーズ)

解説:

2値判別のための仮説集合を $\mathcal{H}$、入力空間を $\mathcal{X}$、出力空間を $\mathcal{Y}$ とする。$\{0,1\}$ などのラベル集合を考えているので、$|\mathcal{Y}|=2$ である。

ここで $\{ x_1, \ldots, x_n \} \subset \mathcal{X}$ に対し、仮説 $h \in \mathcal{H}$ という関数によって、$\{(h(x_1),\ldots,h(x_n))\in\mathcal{Y}^n\mid h\in\mathcal{H}\}$ を考えると、これは仮説(分類器)がどのようなラベルの組み合わせを出力できるかを表している。

その上で、そのような出力の要素数、つまり、分類器の表現能力を表すものとして、 $\Pi_{\mathcal{H}}(x_1,\ldots,x_n)=|\{(h(x_1),\ldots,h(x_n))\in\mathcal{Y}^n\mid h\in\mathcal{H}\}|$ を定義する。

$\Pi_{\mathcal{H}}(x_1,\ldots,x_n)=2^n$ となれば、それはいかなるラベルの組み合わせも分類器が正しく分類できることを意味する。これは shattering と呼ばれる。

そこで、VC次元を、このような完璧な分類が出来るかどうかの境界となる最大のデータ数として、次のように定義出来る:

$$
\begin{equation*}
    \mathrm{VCdim}(\mathcal{H})=\max\left\{ n\in\mathbb{N}\mid\max_{x_1,\ldots,x_n\in\mathcal{X}}\Pi_{\mathcal{H}}(x_1,\ldots,x_n)=2^n \right\}
\end{equation*}
$$

有限の正の VC 次元なら、最大値が存在する。
任意に大きい有限集合を shatter できる場合は $\mathrm{VCdim}(\mathcal{H}) = \infty$ とする。
以上、金森敬文『統計的学習理論』の説明に合わせて `max` を用いたが、外側の `max` を `sup` に置き換えて定義可能。

最適化文脈では、計算量やオラクル数の下界の文脈で類似の概念が使われることがある。

### Wasserstein DRO

文献:

https://arxiv.org/pdf/2608.18123

(Guo, J., Learning the Center and Radius of Wasserstein Ambiguity Sets for Data-Driven Decision Making, arXiv:2608.18123, 2026.)

![WassersteinDRO_Learning-the-Center-and-Radius-of-Wasserstein-Ambiguity-Sets-for-Data-Driven-Decision-Making](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Learning-the-Center-and-Radius-of-Wasserstein-Ambiguity-Sets-for-Data-Driven-Decision-Making.png)

https://doi.org/10.1007/s10107-017-1172-1

(Mohajerin Esfahani, P. and Kuhn, D., Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric: Performance Guarantees and Tractable Reformulations, Mathematical Programming, 171:115–166, 2018. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). 上記の Esfahani and Kuhn (2018) にあたる。)

![WassersteinDRO_Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-1.png)

![WassersteinDRO_Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-2.png)

![WassersteinDRO_Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-3.png)

解説:

Wasserstein DROは、経験分布などを中心、Wasserstein距離を半径とする分布の曖昧性集合を考え、その中の最悪分布に対して意思決定を最適化する手法。
頑健性があって偉い。

### Weber Problem

文献:

https://en.wikipedia.org/wiki/Weber_problem

![WeberProblem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WeberProblem/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Weber_problem>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://arxiv.org/abs/2609.16703

(Hai, N. H., Long, V. S. T., Nam, N. M. and Yen, N. D., Stability Analysis of Generalized Multi-Source Weber Problems, arXiv:2609.16703, 2026.)

![WeberProblem_Stability-Analysis-of-Generalized-Multi-Source-Weber-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WeberProblem/Stability-Analysis-of-Generalized-Multi-Source-Weber-Problems.png)

解説:

Fermet–Weber Problemとも。
[opt100](https://scmopt.github.io/opt100/39Weber.html)でも取り上げられており、「平面上のどこにでも施設を配置できるタイプの立地問題は，Weber問題(Weber problem)とよばれる．」とある。

これの一般化などが研究されているようである。

### Łojasiewicz Inequality

文献:

https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality

![ŁojasiewiczInequality_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/%C5%81ojasiewiczInequality/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

一見するとかなり別々の条件を同じ名前で呼んでいるように見える。
前者は零点集合からの距離と関数値の関係であり、後者は関数値と勾配の関係となっている。
式の形をざっくりと見れば、不等号、絶対値、べき乗、定数などと要素は似ているが、仮定や指数の置き方などに複数の流儀があることには注意が必要。

なお、[Stanisław Łojasiewicz](https://en.wikipedia.org/wiki/Stanis%C5%82aw_%C5%81ojasiewicz)はポーランド人で、Łは[ポーランド語で使われる文字](https://ja.wikipedia.org/wiki/%C5%81)である。

PL不等式も参照のこと。

## 最後に

今後も追加予定です。
