# arXivの2026年のトレンドを集計する

## 概要

[arXivの利用規約](https://info.arxiv.org/help/api/tou.html)に則り、
arXivのAPIを使い、指定分類の論文の件数と共起語句を集計する。
また、その結果をもとに、共起クラスター図を生成する。
そして、各クラスターに関して、どのような話題が多かったか、分野としてどのような進展が得られたのかを概観する。

なお、集計等に利用したコードは、[本レポジトリ](https://github.com/HirokiHamaguchi/QiitaArticles/tree/main/20261299_arXivTrend2026)に置いてある。

## 対象分類と期間

対象は**主分類math.OCとcs.DS、2020年1月〜2026年11月**。

各論文の初回投稿日時(UTC)を基準に集計する。

math.OCは最適化と制御、cs.DSはデータ構造とアルゴリズム解析の分類である。
分類の定義は[arXiv公式の分類表](https://arxiv.org/category_taxonomy)による。
以下のmath.OCの集計では、指定語句に一致する制御系論文を除いている。

月別件数は以下の通り。

![math.OC 月別件数](results/2026-11-rolling12-math-oc/overview/corpus_volume.png)
![cs.DS 月別件数](results/2026-11-rolling12-cs-ds/overview/corpus_volume.png)

生成AIの影響か、近年は特に件数が急増している。

## 直近のTOP100の変化

以下の手順で、直近のTOP100の変化を集計した。
比較する期間は、直近2025年12月〜2026年11月と、直前2024年12月〜2025年11月。

1. 指定分類が主分類の論文だけを使う。
2. math.OCでは題名または要旨に`src/analysis_config.py`の制御系語句があれば除外する。
3. 要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。
4. 隣接する2語を数え、同一論文内の反復と異表記はまとめて1件にする。
5. `src/analysis_config.py`の一般表現・定型句を除く。
6. 直近12か月に20件以上ある語句から、件数順に100語句を選ぶ。同数では語句の辞書順とする。

math.OCの対象論文数は前年期間の3,269件から4,412件へ35.0%増、cs.DSは1,498件から2,741件へ83.0%増だった。
いずれも要旨が空でない論文を数える。

結果は以下の通りである。

![math.OC TOP100](results/2026-11-rolling12-math-oc/overview/selected_changes.png)
![cs.DS TOP100](results/2026-11-rolling12-cs-ds/overview/selected_changes.png)

## 共起クラスター図


### math.OCの話題のまとまり

15群の主な語句と、その語句から読める話題を整理する。群の番号は上の図と対応する。
語句数は論文数ではなく、各群に入ったTOP100語句の数である。

| 群 | 語句数 | 主な語句 | 話題の読み取り |
| --- | ---: | --- | --- |
| C1 | 3 | `bilevel optimization`, `lower level`, `optimality condition` | 二段階最適化と下位問題の最適性条件 |
| C2 | 12 | `mixed integer`, `integer programming`, `linear programming` | 混合整数・線形計画と組合せ最適化 |
| C3 | 4 | `optimal solution`, `optimal value`, `solution set` | 最適解集合と目的値 |
| C4 | 1 | `special case` | 特殊な場合 |
| C5 | 6 | `robust optimization`, `distributionally robust`, `optimal transport` | ロバスト最適化と分布の不確実性 |
| C6 | 1 | `one dimensional` | 単独の次元に関する表現 |
| C7 | 3 | `stochastic optimization`, `optimization algorithm`, `optimization model` | 確率的最適化を含む広いモデル・手法の表現 |
| C8 | 4 | `machine learning`, `neural network`, `gradient based` | 機械学習と勾配に基づく計算 |
| C9 | 3 | `least square`, `low rank`, `computational cost` | 最小二乗・低ランク構造と計算コスト |
| C10 | 1 | `closed form` | 閉形式を表す単独語句 |
| C11 | 37 | `convergence rate`, `lower bound`, `oracle complexity`, `last iterate` | 凸・非凸最適化の収束解析と計算量 |
| C12 | 3 | `error bound`, `feasible set`, `convex set` | 実行可能集合と誤差評価 |
| C13 | 7 | `continuous time`, `dynamical system`, `closed loop` | 連続・離散時間の力学系的な記述 |
| C14 | 5 | `dynamic programming`, `markov decision`, `value function` | 動的計画法と意思決定過程 |
| C15 | 10 | `variational inequality`, `nash equilibrium`, `proximal point` | 変分不等式・均衡と近接点法など |

最も大きいC11には37語句が入り、勾配法の収束率、停留点、オラクル計算量、上下界が同じ群にまとまった。
この中の`lower bound`を次節で詳しく見る。

### cs.DSの話題のまとまり

cs.DSは12群に分けた。語句の共起からは、グラフ問題、近似、計算量、データ構造、上下界、オンライン計算などのまとまりが見える。

| 群 | 語句数 | 主な語句 | 話題の読み取り |
| --- | ---: | --- | --- |
| C1 | 4 | `independent set`, `bipartite graph`, `maximum matching` | 独立集合とマッチングなどのグラフ問題 |
| C2 | 7 | `maximum degree`, `spanning tree`, `connected component` | 次数制約・連結性・全域木 |
| C3 | 14 | `fixed parameter`, `parameterized complexity`, `fpt algorithm` | パラメータ化計算量とグラフ問題 |
| C4 | 11 | `polynomial time`, `np hard`, `time hypothesis` | 実行時間と計算困難性 |
| C5 | 15 | `approximation algorithm`, `approximation ratio`, `submodular function` | 近似保証と組合せ最適化 |
| C6 | 4 | `exact algorithm`, `linear program`, `logarithmic factor` | 厳密解法や計算量に関する語句 |
| C7 | 12 | `shortest path`, `matrix multiplication`, `fine grained` | 最短路・行列積と詳細な計算量解析 |
| C8 | 4 | `linear time`, `dynamic programming`, `time complexity` | 動的計画法と線形時間計算 |
| C9 | 11 | `data structure`, `query time`, `fully dynamic`, `nearest neighbor` | 動的データ構造・問合せ・近傍探索 |
| C10 | 2 | `query complexity`, `one sided` | 問合せ計算量と片側性を表す語句 |
| C11 | 8 | `lower bound`, `upper bound`, `streaming algorithm`, `differential privacy` | ストリーミングやプライバシーに関する上下界 |
| C12 | 8 | `online algorithm`, `competitive ratio`, `randomized algorithm` | オンライン・ランダム化手法と競合比 |

`lower bound`は659件で1位だった。C11には`upper bound`や`matching lower`も入り、
可能な性能とその限界を比較する語彙がまとまっている。
C5の近似保証、C9の問合せ・更新時間、C12の競合比は、評価する性能指標の違いとして読める。

## lower boundに注目する

math.OCでは、要旨に`lower bound`を含む論文が前年期間の113件から362件へ、約3.2倍に増えた。
論文全体の増加率(35.0%)を上回り、出現割合も3.5%から8.2%に上昇した。
直近1年間の要旨の2-gram集計では2位である。
`lower-bound`や`lower bounds`も同じ語句にまとめ、`lower boundary`は含めていない。

この362件を、要旨に現れる語句から、lower boundへの言及目的で自動分類した。
各行の判定表現が一つでもあれば1件と数え、分類間の重複を認める。
表記統一は上の2-gram集計と共通で、論文ごとのラベル修正は行っていない。

| 言及の目的 | 判定表現の例 | 件数 |
| --- | --- | ---: |
| 下界の導出・改善 | `prove/derive/establish … lower bound`, `new/improved lower bound` | 175 |
| 手法・上界の最適性・性能評価 | `match/achieve/attain … lower bound` | 54 |
| 下界の計算・利用 | `compute/use … lower bound`, `lower bound computation` | 41 |
| 背景・仮定・補助評価 | `known/existing lower bound`, 変数・ステップ幅の下限など | 25 |
| 上記の規則では判定できず | — | 97 |

`prove … lower bound`と`prove … algorithm matches a lower bound`は区別する。
また、下界が既知の上界に一致する場合は「導出・改善」、提案手法が下界に一致・近接する場合は「手法・上界の最適性・性能評価」とする。
「背景・仮定・補助評価」は、ほかの目的の表現が見つからない場合に数える。

したがって、362件すべてが下界そのものを主題とする論文ではない。
自動分類では54件で、手法や上界を下界と比較する表現を検出した。
この集計は明示的な表現を数えたものであり、書き方による取りこぼしはある。

参考として、題名にも`lower bound`を含む44件の話題を下表に示す。
各論文の要旨に基づき、主な話題を一つずつ割り当てた。

| 主な話題 | 件数 | 論文(arXiv ID) |
| --- | ---: | --- |
| 非凸最適化の停留点探索 | 7 | [2512.18713](https://arxiv.org/abs/2512.18713), [2608.09004](https://arxiv.org/abs/2608.09004), [2609.28202](https://arxiv.org/abs/2609.28202), [2610.00245](https://arxiv.org/abs/2610.00245), [2610.00275](https://arxiv.org/abs/2610.00275), [2610.02791](https://arxiv.org/abs/2610.02791), [2610.22208](https://arxiv.org/abs/2610.22208) |
| Frank–Wolfe・線形最小化オラクル | 4 | [2602.04378](https://arxiv.org/abs/2602.04378), [2602.22608](https://arxiv.org/abs/2602.22608), [2605.10595](https://arxiv.org/abs/2605.10595), [2610.13590](https://arxiv.org/abs/2610.13590) |
| ステップ幅によるGDの加速 | 4 | [2607.02053](https://arxiv.org/abs/2607.02053), [2608.10418](https://arxiv.org/abs/2608.10418), [2609.02855](https://arxiv.org/abs/2609.02855), [2609.04032](https://arxiv.org/abs/2609.04032) |
| 凸最適化の情報モデル・正則性 | 5 | [2607.13335](https://arxiv.org/abs/2607.13335), [2607.16558](https://arxiv.org/abs/2607.16558), [2610.00345](https://arxiv.org/abs/2610.00345), [2611.05527](https://arxiv.org/abs/2611.05527), [2611.38643](https://arxiv.org/abs/2611.38643) |
| minimax・bilevel・行列ゲーム | 5 | [2609.14233](https://arxiv.org/abs/2609.14233), [2609.21905](https://arxiv.org/abs/2609.21905), [2609.35206](https://arxiv.org/abs/2609.35206), [2610.01662](https://arxiv.org/abs/2610.01662), [2610.02095](https://arxiv.org/abs/2610.02095) |
| 確率的最適化・PL条件・漸近速度 | 5 | [2604.13965](https://arxiv.org/abs/2604.13965), [2606.28278](https://arxiv.org/abs/2606.28278), [2609.32729](https://arxiv.org/abs/2609.32729), [2610.11693](https://arxiv.org/abs/2610.11693), [2609.34303](https://arxiv.org/abs/2609.34303) |
| 幾何・制約付き変分不等式 | 3 | [2610.12184](https://arxiv.org/abs/2610.12184), [2610.26815](https://arxiv.org/abs/2610.26815), [2609.32981](https://arxiv.org/abs/2609.32981) |
| 線形方程式 | 1 | [2609.10874](https://arxiv.org/abs/2609.10874) |
| 通信・ピボット規則 | 2 | [2606.12675](https://arxiv.org/abs/2606.12675), [2512.16684](https://arxiv.org/abs/2512.16684) |
| ランク・Ramsey型の構造量 | 4 | [2602.21570](https://arxiv.org/abs/2602.21570), [2605.14058](https://arxiv.org/abs/2605.14058), [2610.11950](https://arxiv.org/abs/2610.11950), [2608.18769](https://arxiv.org/abs/2608.18769) |
| 体積・反応速度・摂動応答 | 3 | [2606.01754](https://arxiv.org/abs/2606.01754), [2608.12109](https://arxiv.org/abs/2608.12109), [2610.05164](https://arxiv.org/abs/2610.05164) |
| 混合整数計画の実行不能性 | 1 | [2611.39046](https://arxiv.org/abs/2611.39046) |

[集計コード](src/analysis.py) / [判定規則](src/lower_bound_purposes.py) / [44件の要旨別メモ](#appendix-44件の要旨別メモ)

同じlower boundでも、評価する量や役割は異なる。
[高階の滑らかさと一様凸性の次数が一致する場合の下界](https://arxiv.org/abs/2611.05527)は、
決定論的手法の問合せ数について既存の上界に一致する下界を示す。
[相対勾配誤差がある場合の下界](https://arxiv.org/abs/2611.38643)は、
線形包条件の下で、条件数と誤差の大きさが加速収束に与える制約を調べる。
一方、[混合整数線形計画の実行不能部分系に関する下界](https://arxiv.org/abs/2611.39046)は、
必要な制約などの最小個数を下から評価し、得られた部分系の最小性を検証するためのものである。

## Appendix: 44件の要旨別メモ

math.OCの対象362件のうち、題名にもlower bound(s)がある44件をまとめる。
各論文の要旨に基づき、下界の役割と主な話題をまとめた。

役割の「導出・改善」は解析的な下界の証明、「一致する上界・手法」は本研究の上界と下界の一致、
「計算・利用」は具体的な下界値を求めたり解法に使ったりすることを指す。複数の役割がある場合は併記する。

### 下界の導出・改善 / 凸最適化の情報モデル (2607.13335)

- [Closing the Oracle-Complexity Gap in Derivative-Free Convex Optimization: A Near-Quadratic Lower Bound from Exact Function Values](https://arxiv.org/abs/2607.13335)

勾配を使わず、正確な関数値だけで凸Lipschitz関数を最小化する決定論的手法を対象とする。次元に応じた所定の精度では、必要な問合せ数が次元のほぼ二乗になると示し、既知の上界との差を縮める。整数変数を含む場合にも拡張する。

### 下界の導出・改善 / 凸最適化の情報モデル (2607.16558)

- [Near-Optimal Lower Bounds for Randomized Algorithms in Exact Value Zeroth-Order Convex Optimization](https://arxiv.org/abs/2607.16558)

単位球上の凸Lipschitz関数を、正確な関数値だけで最小化する問題を扱う。過去の観測に応じて問合せを選ぶランダム化手法にも適用できる下界を導き、次元と要求精度によって必要な問合せ数がどう変わるかを示す。成功確率を少なくとも半分とする保証を対象とする。

### 下界の導出・改善 / 凸最適化の情報モデル (2610.00345)

- [Lower Bounds For Gradient-Free Convex Optimization And Convex-Concave Saddle-Point Problems](https://arxiv.org/abs/2610.00345)

滑らかな凸関数を正確な関数値だけで最小化するランダム化手法について、次元・滑らかさ・要求精度に依存する下界を示す。問合せ位置を制限しない場合や強凸関数も扱う。さらに双線形ゲームなどの鞍点問題へ広げ、関数値と一部の勾配を併用する場合も調べる。

### 下界の導出・改善 / 凸最適化の情報モデル・正則性 (2611.05527)

- [Tight Lower Bounds under Matched High-Order Hölder Smoothness and Uniform Convexity](https://arxiv.org/abs/2611.05527)

高階微分のHölder連続性と一様凸性の次数が一致する凸最適化を扱う。所定の階数までの微分を使う決定論的手法について、条件数と要求精度に依存する問合せ数の下界を示す。既存の上界と一致し、次数が異なる場合の既知結果に残っていた一致次数の場合を埋める。

### 下界の導出・改善 / 凸最適化の情報モデル・正則性 (2611.38643)

- [Applying Potential Theory to Lower Bounds for Gradient Methods with a Relative Error Oracle](https://arxiv.org/abs/2611.38643)

相対誤差を含む勾配を使う、滑らかな強凸最適化の一次法を扱う。線形包条件の下で、固定されたアフィン摂動を持つ二次関数による下界を示す。行列摂動論とポテンシャル理論を用い、条件数と相対誤差が加速収束率に与える影響を定量化する。

### 下界の導出・改善 / Frank-Wolfeと線形最小化オラクル (2602.04378)

- [Lower Bounds for Frank-Wolfe on Strongly Convex Sets](https://arxiv.org/abs/2602.04378)

目的関数と制約集合がともに滑らかで強凸でも、Frank–Wolfe法に必要な反復数が誤差の平方根の逆数程度になる例を構成する。単位球上の強凸二次関数を用い、既知の一様な上界が改善できないことを示す。最適解の位置によって速くなる場合とは区別している。

### 下界の導出・改善 / Frank-Wolfeと線形最小化オラクル (2602.22608)

- [Lower Bounds for Linear Minimization Oracle Methods Optimizing over Strongly Convex Sets](https://arxiv.org/abs/2602.22608)

制約集合上の線形最小化と目的関数の勾配を利用する、決定論的手法一般を対象とする。目的関数と集合が強凸でも、所定の目的値誤差に達するまで一定数の問合せが必要と示す。特定のFrank–Wolfe更新に限らず、同じ情報を使う手法全体に限界を与える。

### 下界の導出・改善 / Frank-Wolfeと線形最小化オラクル (2605.10595)

- [Curvature-Dependent Lower Bounds for Frank-Wolfe](https://arxiv.org/abs/2605.10595)

制約集合の曲がり方を表す一様凸性の次数と、Frank–Wolfe法の収束速度の関係を調べる。厳密な直線探索または所定の短いステップを使う場合に、既知の収束率と一致する下界を示す。目的関数が誤差境界条件を満たす場合にも拡張する。

### 下界の導出・改善 / Frank-Wolfeと線形最小化オラクル (2610.13590)

- [Lower Bounds for Randomized Linear-Oracle Optimization over Strongly Convex Sets](https://arxiv.org/abs/2610.13590)

強凸な集合上で、勾配と線形最小化を利用するランダム化手法の限界を調べる。問合せ回数を増やしても、目的値誤差にはその二乗の逆数程度の下界が残ると示す。出力が常に実行可能という条件の下で、高確率の保証や停止時刻も扱う。

### 下界の導出・改善 / 勾配法のステップ幅による加速 (2607.02053)

- [Lower Bounds for Anytime Acceleration of Gradient Descent](https://arxiv.org/abs/2607.02053)

停止する反復数を事前に知らずに使える勾配法で、ステップ幅の工夫だけによる加速の限界を調べる。正のステップ幅列を対象に、目的値誤差と勾配ノルムの二乗について下界を与える。特に後者では、反復数の逆数より速い一様な減少率を実現できないと示す。

### 下界の導出・改善 / 勾配法のステップ幅による加速 (2608.10418)

- [A lower bound for stepsize-based acceleration of gradient descent](https://arxiv.org/abs/2608.10418)

滑らかな凸最適化で、モメンタムを使わず、ステップ幅の選択だけで勾配法をどこまで加速できるかを調べる。最後の反復点の目的値誤差に、反復数の約1.93乗の逆数という下界を与える。一般の一次法に対する古典的な下界より強い制約となる。

### 下界の導出・改善 / 勾配法のステップ幅による加速 (2609.02855)

- [Improved Gradient Descent Lower Bounds Beyond Nesterov](https://arxiv.org/abs/2609.02855)

事前に決めたステップ幅列を使う勾配法について、滑らかな凸最適化での加速限界を改善する。反復数を事前に知る場合と知らない場合の両方で、目的値誤差の新しい下界を示す。負のステップ幅も許した広い設定で成立する点が特徴である。

### 下界の導出・改善 / 勾配法のステップ幅による加速 (2609.04032)

- [Stronger Lower Bounds for (Non-)Anytime Acceleration of Gradient Descent](https://arxiv.org/abs/2609.04032)

滑らかな凸最適化で、反復中の観測に応じて変更しない決定論的なステップ幅列を対象とする。一定でないステップ幅による勾配法の加速について、反復数を事前に知る場合と知らない場合の双方で、従来より強い下界を示す。

### 下界の導出・改善・下界に一致する上界・手法 / 非凸最適化の停留点探索 (2512.18713)

- [Tight Lower Bounds and Optimal Algorithms for Stochastic Nonconvex Optimization with Heavy-Tailed Noise](https://arxiv.org/abs/2512.18713)

勾配ノイズの分散が有限とは限らず、より低次のモーメントだけを仮定する非凸最適化を扱う。平均的な滑らかさも緩めた設定で必要サンプル数の下界を導き、分散削減付き手法が期待値で一致することを示す。Hessianノイズや高確率保証も検討する。

### 下界の導出・改善 / 非凸最適化の停留点探索 (2608.09004)

- [A Tight Lower Bound for Smooth Nonconvex Stochastic Optimization with Bounded Gradient Noise](https://arxiv.org/abs/2608.09004)

勾配ノイズが確率1で有界な非凸最適化を扱う。毎回新しいサンプルを使う情報モデルで、任意の適応的ランダム化手法に必要な問合せ数を示す。ノイズの分散だけを制限する場合より強い仮定でも、標準的な計算量の次数は改善できないとする。

### 下界の導出・改善・下界に一致する上界・手法 / 非凸最適化の停留点探索 (2609.28202)

- [Matching Upper and Lower Bounds for Higher-Order Nonconvex Finite-Sum Optimization](https://arxiv.org/abs/2609.28202)

有限個の非凸関数の和について、各成分の関数値から高階微分までを一度に得られるモデルを扱う。勾配が小さい点を見つける問合せ数を、成分数・微分の階数・精度への依存まで特徴付ける。一成分ごとの高階滑らかさを仮定し、上界と下界の一致を示す。

### 下界の導出・改善 / 非凸最適化の停留点探索 (2610.00245)

- [Matching Lower Bounds for Randomized First-Order Methods in Hessian-Lipschitz Nonconvex Optimization](https://arxiv.org/abs/2610.00245)

勾配とHessianがともにLipschitzな非凸関数で、正確な関数値と勾配だけを使う手法を対象とする。高次元の最悪ケースでは、適応的なランダム化を許しても、既存の決定論的手法の精度依存を改善できないことを問合せ数の下界で示す。

### 下界の導出・改善 / 非凸最適化の停留点探索 (2610.00275)

- [Joint Lower Bounds for Zeroth-Order Nonconvex Optimization on Euclidean Balls](https://arxiv.org/abs/2610.00275)

Euclid球内で確率的な関数値だけを観測し、Goldstein停留性を満たす点を探す問題を扱う。球内に停留点が存在すると分かっていても、次元・近傍半径・残差精度に依存する問合せ数が必要と示す。同一サンプルを保持して再問合せできる手法にも適用する。

### 下界の導出・改善 / 非凸最適化の停留点探索 (2610.02791)

- [Finding Stationary Points under Higher-Order Smoothness: Trapping Algorithms and First-Order Lower Bounds](https://arxiv.org/abs/2610.02791)

高階の滑らかさを持つ関数で、関数値だけ、または勾配だけから近似停留点を探す。低次元と一般次元で探索アルゴリズムを示す一方、高次元では勾配だけを使うランダム化手法の下界を証明する。滑らかさの階数と利用情報の強さを区別する研究である。

### 下界の導出・改善 / 非凸最適化の停留点探索 (2610.22208)

- [Gradient-Hessian Query Tradeoffs: Matching Lower Bounds in Logarithmic Dimension](https://arxiv.org/abs/2610.22208)

HessianがLipschitzな非凸関数で、関数値・勾配の問合せと完全Hessianの問合せを別予算として数える。Hessianの利用回数を制限したとき、勾配が小さい点を得るために必要な通常問合せ数を示す。次元が予算規模の対数程度でも成立する下界を与える。

### 下界の導出・改善 / minimax・bilevel・行列ゲーム (2609.14233)

- [Lower Bounds for Nonconvex-Concave Minimax Optimization](https://arxiv.org/abs/2609.14233)

非凸凹minimax問題で、双対変数の領域を有界とし、最大化後の目的関数のMoreau包絡で停留性を測る。共同の滑らかさ、初期目的値差、双対領域の大きさなどを明示し、所定の精度を達成する一次情報の問合せ数を下から抑える。

### 下界の導出・改善 / minimax・bilevel・行列ゲーム (2609.21905)

- [An $Ω(κ_y^8ε^{-6})$ Lower Bound for Stochastic NC-SC Bilevel Optimization with First-order Oracles](https://arxiv.org/abs/2609.21905)

上位が非凸、下位が強凸の二段階最適化で、両段階の不偏な確率的勾配だけを使うモデルを扱う。上位目的関数の近似停留点を求めるために必要な問合せ数を、下位問題の条件数・精度・ノイズ分散に依存する形で示す。

### 下界の導出・改善 / minimax・bilevel・行列ゲーム (2609.35206)

- [Tight Lower Bounds for Stochastic Nonconvex-Strongly-Concave Minimax Optimization](https://arxiv.org/abs/2609.35206)

非凸強凹minimax問題で、最大化後の目的関数の近似停留点を探す。分散有界の場合と、さらに平均的滑らかさを仮定する場合に分け、条件数と要求精度への依存が既知の上界に一致する下界を示す。非凸最小化の困難例をminimax問題へ移す構成を用いる。

### 下界の導出・改善 / minimax・bilevel・行列ゲーム (2610.01662)

- [Lower Bounds for Stochastic First-Order Algorithms with Variance Reduction in Nonconvex--Concave Minimax Optimization](https://arxiv.org/abs/2610.01662)

非凸凹minimaxで、分散削減を許す一方、新しい座標の利用を制約するzero-respecting手法群を対象とする。Moreau包絡で測る停留性について、精度・双対領域半径・ノイズへの依存を下から抑える。非凸強凹の場合にも補完的な下界を与える。

### 下界の導出・改善 / 数値線形代数・線形方程式 (2609.10874)

- [A Simple Complexity Lower Bound for Solving $Ax=b$](https://arxiv.org/abs/2609.10874)

条件数が与えられた線形方程式Ax=bを、行列ベクトル積だけで相対誤差まで解く問題を扱う。次元を制限しない最悪ケースでは、ランダム化しても条件数と精度に依存する回数が必要と示す。強凸二次関数の最小化に対する古典的な下界も帰結する。

### 下界の導出・改善 / 行列ゲーム・鞍点問題 (2610.02095)

- [Randomized Matvec Lower Bounds for Simplex-Based Matrix Games](https://arxiv.org/abs/2610.02095)

球と単体、または二つの単体を戦略領域とする行列ゲームを扱う。行列と任意のベクトルとの積および転置積を得られるモデルで、完全な鞍点ギャップを小さくする問合せ数の下界を示す。任意の適応的ランダム化手法に対し、既存上界と対数因子を除いて一致する。

### 下界の導出・改善 / 確率的最適化・PL条件・漸近速度 (2604.13965)

- [Understanding the Variance Dichotomy in Continuous Simulation Optimization: A Minimax Lower Bound Perspective](https://arxiv.org/abs/2604.13965)

連続シミュレーション最適化で、決定論的な場合とノイズがある場合の収束速度の隔たりを調べる。有限の実験予算では、分散に依存する下界項と依存しない項の大きい方が支配すると示す。小ノイズ・小予算では決定論的な難しさが現れるという説明を与える。

### 下界の導出・改善 / 確率的最適化・PL条件・漸近速度 (2606.28278)

- [Sharp First-Order Lower Bounds under $α$-Polyak-Lojasiewicz Conditions](https://arxiv.org/abs/2606.28278)

勾配の大きさと目的値誤差を結ぶ一般化PL条件を対象とする。指数が2未満では、大域的な滑らかさと大域PL条件が非自明な関数を排除するため、初期部分レベル集合に条件を限定する。この設定で、決定論的・確率的一次法の精度依存が鋭い下界を示す。

### 下界の導出・改善 / 確率的最適化・PL条件・漸近速度 (2609.32729)

- [Revisiting AdaGrad in Stochastic Convex Optimization: Last Iterates, High Probability, and Lower Bounds](https://arxiv.org/abs/2609.32729)

確率的凸最適化におけるAdaGradとAdaGrad-Normを調べる。最終反復点に普遍的な収束率がない場合や、分散有界だけでは高確率保証が得られない場合を示す。平均反復点についても下界を構成し、最終点か平均点か、期待値か高確率かで限界を区別する。

### 下界に一致する上界・手法 / 確率的最適化・PL条件・漸近速度 (2610.11693)

- [Matching the Lower Bounds: Stochastic Contracting Cubic Newton and Its Optimal Acceleration](https://arxiv.org/abs/2610.11693)

勾配とHessianを確率的な推定値でしか得られない凸最適化で、三次モデルを使うNewton法と加速版を提案する。各ノイズの分散と決定論的誤差からなる収束率を導き、加速版が既知の下界の三つの項に一致すると示す。下界は提案手法の最適性の基準として用いる。

### 下界の導出・改善・下界に一致する上界・手法 / 確率的最適化・PL条件・漸近速度 (2609.34303)

- [Asymptotic Lower Bounds for Continuous Optimization](https://arxiv.org/abs/2609.34303)

有限反復数での最悪ケース下界を、Hilbert空間上の漸近的な下界へ変換する方法を提案する。加速勾配法や非凸勾配法について、既知の漸近保証が改善できないことを示す。確率的凸最適化では有限次元の改良手法と、それに一致する一次元の下界も与える。

### 下界の導出・改善 / 幾何と制約付き変分不等式 (2610.12184)

- [Geodesically Convex Optimization in Hyperbolic Space: Matching Lower Bounds](https://arxiv.org/abs/2610.12184)

双曲空間上の大域Lipschitzな測地凸関数を、正確な関数値とRiemannian劣勾配で最小化する。適応的な決定論的手法一般に対し、曲率と要求精度の両方に鋭い問合せ数の下界を示す。過去の下界にあった問合せ位置や出力の制限を取り除く。

### 下界の導出・改善 / 幾何と制約付き変分不等式 (2610.26815)

- [Tight lower bounds for Lipschitz geodesically convex optimization on hyperbolic space](https://arxiv.org/abs/2610.26815)

双曲空間上のLipschitzな測地凸関数を最小化する一次情報の問合せ数を調べる。曲率と解までの距離からなる量、および精度への依存が、既知の劣勾配法の上界と一致する下界を示す。問合せ位置を制約した従来の困難例を、決定論的手法一般へ拡張する。

### 下界の導出・改善・下界に一致する上界・手法 / 幾何と制約付き変分不等式 (2609.32981)

- [Primal Methods for Constrained Variational Inequalities: Optimal Rates, Feasibility Trade-offs, and Lower Bounds](https://arxiv.org/abs/2609.32981)

凸関数で記述された制約付き単調変分不等式を、制約の局所線形近似に基づくprimal手法で解く問題を扱う。ギャップの収束率と実行可能性違反のトレードオフを調べ、制限された手法群の計算量下界を示す。最適な収束率を持つ手法も提案する。

### 下界の導出・改善 / 通信とピボット規則 (2606.12675)

- [A Communication Complexity Lower Bound for Nonuniformly Convex Consensus Optimization](https://arxiv.org/abs/2606.12675)

時間とともに変わる通信ネットワーク上で、各ノードが私有関数を持つ分散凸最適化を扱う。近隣との同期通信だけで合意解を得るために必要なラウンド数を示す。ネットワークと全体目的関数の条件数に依存し、各所で正則性が一様な場合との違いを明らかにする。

### 下界の導出・改善 / 通信とピボット規則 (2512.16684)

- [Lower bounds for ranking-based pivot rules](https://arxiv.org/abs/2512.16684)

単体法、MDPの方策反復、parity gameの戦略改善で、改善候補の順位に基づく規則を対象とする。入力から利用できる情報と記憶の有無で規則群を定義し、それぞれに超多項式・準指数的な反復数の下界を示す。個々の規則ごとの困難例を統一的に扱う。

### 下界の導出・改善 / ランクと組合せ的な構造量 (2602.21570)

- [Narrowing the Gap: SOS Ranks of $4 \times 3$ Biquadratic Forms and a Lower Bound of $8$](https://arxiv.org/abs/2602.21570)

4変数と3変数からなる双二次形式を、平方和として表すのに必要な平方の数を調べる。ちょうど8個必要な具体例を構成し、最大SOSランクの既知下界を改善する。特定の構造を持つ部分クラスについても厳密値や上界を与え、残る探索対象を絞り込む。

### 下界の計算・利用 / ランクと組合せ的な構造量 (2605.14058)

- [Computing Lower Bounds on the Nonnegative Rank via Non-Convex Optimization Solvers](https://arxiv.org/abs/2605.14058)

非負行列の非負ランクについて、fooling set、rectangle covering、hyperplane separation、self-scaledという既知の四種類の下界を計算する。非凸最適化の定式化と実装を与え、従来値のなかった行列の評価や既存計算法との性能比較を行う。

### 下界の計算・利用 / ランクと組合せ的な構造量 (2610.11950)

- [Computing Lower Bounds on the Non-negative Rank via SAT Solvers](https://arxiv.org/abs/2610.11950)

非負ランクを下から評価するrectangle coveringなどを、SATソルバーで計算する定式化を提案する。既知の下界の仕組みを利用して具体的な行列の評価値を改善する。多面体の拡張複雑度との対応を通じ、一部の正多角形の拡張複雑度も決定する。

### 下界の計算・利用 / ランクと組合せ的な構造量 (2608.18769)

- [An Integer Programming Approach to Compute Lower Bounds for Ramsey Numbers Using Circulant Graphs](https://arxiv.org/abs/2608.18769)

Ramsey数の下界を、禁止された単色クリークを含まない具体的な辺彩色の構成によって証明する。探索対象を巡回対称なcirculant graphに制限し、整数計画で扱う変数を削減する。下界はアルゴリズムの限界ではなく、条件を満たす組合せ構造の存在を示す量である。

### 下界の導出・改善 / 体積・反応速度・摂動応答 (2606.01754)

- [An Improved Lower Bound for the Three-Dimensional Blaschke--Lebesgue Problem from Spectral and Dual Perspectives](https://arxiv.org/abs/2606.01754)

3次元の等幅凸体で、幅を固定したときに体積がどこまで小さくなれるかを調べる。支持関数、球面調和関数によるスペクトル評価などから既知の体積下界を改善する。得られた評価はLagrange双対の下界としても解釈され、未解決の最小体積問題を絞り込む。

### 下界の導出・改善 / 体積・反応速度・摂動応答 (2608.12109)

- [On the Convergence Rate Lower Bound of Biochemical Computational Modules](https://arxiv.org/abs/2608.12109)

化学種の濃度が定常状態で計算結果を表す生化学反応ネットワークを扱う。有限時間での計算精度を評価するため、定常状態への収束速度とJacobianの固有値を結び付ける。反応速度定数が収束速度の範囲にどう影響するかを、下界と数値例で示す。

### 下界の導出・改善 / 体積・反応速度・摂動応答 (2610.05164)

- [Chebyshev-Exact Acceleration under Hessian Variation, II: Computer-Assisted Variational Lower Bound](https://arxiv.org/abs/2610.05164)

固定二次関数上でChebyshev最適な終端誤差を持つ二段漸化式でも、各段階のHessian変動への感度は異なる。その一次応答ノルムを下から抑え、特定の漸化式がほぼ最適と示す。下界の対象は通常の問合せ数ではなく摂動への応答で、区間演算による証明書も用いる。

### 下界の計算・利用 / 混合整数計画の実行不能性 (2611.39046)

- [Lower Bounds for Minimum-Cardinality Infeasible Subsystems in Mixed-Integer Linear Programs](https://arxiv.org/abs/2611.39046)

実行不能な混合整数線形計画から、最小個数の制約・変数境界・整数条件で実行不能性を保つ部分系を探す。暗黙のhitting-set定式化を分枝カット法で解き、最小個数の下界を求める。30例の約半数で上下界が一致し、一部では厳密算術の証明書も確認する。
