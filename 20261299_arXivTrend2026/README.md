# arXivの2026年のトレンドを集計する

本記事は、[数理最適化 Advent Calendar 2026](https://qiita.com/advent-calendar/2026/mathematical-optimization) の18日目の記事です。

## 導入

数理最適化は、数学上の理論としての最適化を主に指し、実用的な道具としても活躍する一方で、基礎的な研究分野としても発展しています。
2026年、研究分野としての数理最適化では、どのようなことが話題になっていたのでしょうか。
本記事はそれを調べ、いくつかの話題などを紹介することを目的とします。
後半はやや専門的ではありますが、前半は文系の方でも読めることを目指しています。
面白いと思って頂ければ幸いです。

## 方法

研究における話題を調べるには、近年の論文を調べるのが自然です。
おおまかに、数理最適化は

* 連続最適化 (変数が実数 $\mathbb{R}$ などの、連続値を取る最適化問題)
* 離散最適化 (変数が整数 $\mathbb{Z}$ などの、離散値を取る最適化問題)

に大別されます。

一部の方はご存じかも知れませんが、理系の理論的な論文の殆どは、[arXiv](https://arxiv.org/)と呼ばれるサイトにまずはアップロードされます。
そして、これらの分野はそれぞれ、[arXivの分類](https://arxiv.org/category_taxonomy)で言うと、

* 連続最適化: [math.OC](https://arxiv.org/list/math.OC/recent) (mathematics > Optimization and Control)
* 離散最適化: [cs.DS](https://arxiv.org/list/cs.DS/recent) (computer science > Data Structures and Algorithms)

に対応します。
前者については、制御系の論文も含まれ、もちろん制御も非常に重要な分野ですが、本記事では除外させて頂きました。
後者については、いわゆるデータ構造の論文も含まれますが、数としては少数だったので、今回はそのまま集計しました。
その上で、まずは月毎の論文本数を調べます。

次に、具体的な語句単位での傾向を見る為に、今回はそれらの分類でアップロードされた、直近1年間の論文のAbstract (要旨)に出てくる単語の組み合わせを集計しました。
隣接する2単語 (2-gram, 例えば、 "The quick brown fox" という文章では、"The quick", "quick brown", "brown fox" の3つの2-gramがある) を数え、件数順に並べます。
なお、2-gram解析の詳細などに関しては、以下の詳細をご覧ください。例えば、"of the" や "this paper" など、一般的な表現や意味の薄い語句は手動で取り除いています。

<details>
<summary>詳細</summary>

今回はarXiv APIを使い、[利用規約](https://info.arxiv.org/help/api/tou.html)に則り解析を行いました。
なお、利用したコードは[こちらのレポジトリ](https://github.com/HirokiHamaguchi/QiitaArticles/tree/main/20261299_arXivTrend2026)にあります。

対象論文は、UTCで2020年1月1日から2026年11月30日までにarXivへ初版が投稿された論文のうち、主分類がmath.OCまたはcs.DSであるものです。
題名と要旨には初版ではなく、2026年12月18日に取得した版のものを用いました。トレンド分析としては悪手かも知れませんが、誤植修正の可能性を考慮すると、最新版の方が適していると考えたためです。
語句の比較には直近12か月として2025年12月〜2026年11月を、前年同期として2024年12月〜2025年11月を用いました。
なので、正確には2026年のトレンドというよりは、直近1年のトレンド、ということになりますが、アドベントカレンダーの性質上ご了承ください。

先述の通り、math.OCには最適化と制御の両分野が含まれます。
そのため、以下の語句のいずれかが題名または要旨に含まれる論文を、制御系の論文として集計対象から除外しました。

```txt
optimal control; stochastic control; feedback control; model predictive control; control system; control theory; controller; controllability; observability; stabilization; stabilisation; hamilton jacobi bellman; hjb; linear quadratic regulator;
```

2-gramのランキングに関しては、その語句が少なくとも1回はその要旨に現れる直近12か月の論文数を、以下の手順で数えたのち、同数の場合は辞書順としてランク付けしました。
まず、以下のような前処理を行いました。

1. 文字列をUnicodeのNFKCで正規化し、英字の大文字と小文字を区別しない形にそろえる。ダッシュとアポストロフィの表記揺れも統一する。
2. LaTeX形式のインライン数式と別行立ての数式を除き、残ったLaTeXコマンドも区切りとして扱う。ピリオド、疑問符、感嘆符、セミコロン、コロン、空行でも区切る。
3. 各区間から、文字または数字が連続する部分を単語として取り出す。単語内部のハイフンとアポストロフィは保持するが、英字間のハイフンは単語の区切りに変換する。例えば `primal-dual` と `primal dual` は同じ形になる。一方で、 `3D` のような英数字を含む表記は保持しました。
4. 否定の接頭辞 `non-` と、独立した `non` に続く語は結合する。例えば `non-convex` と `non convex` はともに `nonconvex` としました。
5. いくつかの条件の下、以下の規則で単複形を統合する。尤も、やや不完全かも知れません。
   * 3文字以下の単語と、次の例外語は変更しない: `adams`、`analysis`、`axes`、`bases`、`basis`、`bias`、`chaos`、`dynamics`、`economics`、`lens`、`mathematics`、`mechanics`、`news`、`physics`、`series`、`species`、`statistics`。
   * 不規則な形は次のように置換する: `analyses` → `analysis`、`hypotheses` → `hypothesis`、`matrices` → `matrix`、`indices` → `index`、`vertices` → `vertex`。
   * 5文字以上で末尾が `ies` の語は、その部分を `y` に置き換える。
   * 末尾が `sses`、`ches`、`shes`、`xes`、`zzes` のいずれかである語は、末尾の `es` を取り除く。
   * それ以外で末尾が `s` である語は、末尾が `ss`、`us`、`is`、`ics` の場合を除き、最後の `s` を取り除く。

その上で、2語の少なくとも一方が数字や記号だけからなる場合や、次のいずれかの語が現れる場合を2-gramから除きました。
前者のリストは単に一般的なn-gram解析における[stop words](https://nlp.stanford.edu/IR-book/html/htmledition/dropping-common-terms-stop-words-1.html)で、後者のリストは一部主観的ではありますが、今回の目的とは関係の薄い定型句を手動で選別し定めました。

```txt
a an and are as at be been by for from in into is it of on or our that the their this to
using via was we were with
```

```txt
allow allowing allows also although another any approach approaches because been being
between both broad but can cannot certain class classes demonstrate demonstrated
demonstrates derive derived derives develop developed develops do does each either
establish established establishes et every existing experiment experiments extensive few
findings first framework frameworks further furthermore general given has have hence
here however illustrate illustrated illustrates improve improved improves include
included includes including introduce introduced introduces investigate investigated
investigates its itself main many may method methods moreover most much need neither new
next non not novel numerical only other otherwise over own paper papers particularly
present presented presents previous previously problem problems propose proposed
proposes prove proved proves provide provided provides rather recent recently require
required requires requiring result results retain retaining same several show shown
shows significant significantly simulations some standard studies study such
sufficiently suitable than then there therefore these they those through thus together
two under unlike us various very where whereas whether which while whose will without
would yet
```

さらに、以下も手動で例外扱いにしています、学問的な意味が薄い表現だと考えたためです。
とはいえ、どこまでを線引きするかは難しく、やや恣意的な判断であった可能性を否めないことは、ここに記させて頂きます……。
ここは;で区切りを示しています。

```txt
across all; algorithm achieve; algorithm achieving; algorithm based; algorithm must;
algorithm parameterized; algorithm run; algorithm running; algorithm use; all vertex;
based algorithm; based optimization; best known; best possible; bound hold; bound
showing; bound up; case time; computational efficiency; convergence properties;
efficient algorithm; et al; even if; even when; extensively studied; finite number;
finitely many; hard even; hard when; high quality; hold even; improving upon;
independent interest; input graph; known algorithm; known bound; known lower; known
upper; least one; long standing; mild assumption; more generally; near optimal; no
polynomial; o n; open question; optimal up; order oracle; per iteration; prior work;
programming algorithm; remained open; rule out; sequence generated; sufficient
condition; technical contribution; time algorithm; time approximation; time bound; time
per; time when; total number; trade off; uniformly bounded; uniformly over; well known;
well studied; when parameterized; wide range; widely used
```

</details>

## 結果

### 月別件数

![math.OC 月別件数](results/2026-11-rolling12-math-oc/overview/corpus_volume.png)

![cs.DS 月別件数](results/2026-11-rolling12-cs-ds/overview/corpus_volume.png)

## 直近のTOP30の変化

前年からの変化は、同じ語句について、直近12か月の件数から前年同期の件数を引いた差で表した。
図にはTOP100のうち上位30語句を10位ずつ示し、表には100位までの語句を示す。
図中の数値は直近12か月の件数、黒い横線は前年同期の件数を表す。
青色の部分は前年同期からの増加分、オレンジ色の斜線部分は減少分を表す。

上位30語句を10位ずつ3段に分けて示す。

![math.OC TOP30](results/2026-11-rolling12-math-oc/overview/selected_changes_top30.png)

![cs.DS TOP30](results/2026-11-rolling12-cs-ds/overview/selected_changes_top30.png)

### TOP100一覧

各分類の語句を直近12か月の件数順に並べる。

<!-- 表の更新: uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/update_top100_table.py -->
<!-- top100-table:begin -->

| 順位 | math.OC | cs.DS |
| ---: | --- | --- |
| 1 | convergence rate | lower bound |
| 2 | lower bound | polynomial time |
| 3 | mixed integer | worst case |
| 4 | objective function | approximation algorithm |
| 5 | second order | running time |
| 6 | large scale | upper bound |
| 7 | strongly convex | np hard |
| 8 | worst case | randomized algorithm |
| 9 | gradient descent | competitive ratio |
| 10 | convex optimization | data structure |
| 11 | upper bound | deterministic algorithm |
| 12 | primal dual | constant factor |
| 13 | stationary point | linear time |
| 14 | optimal solution | approximation ratio |
| 15 | convergence guarantee | directed graph |
| 16 | step size | undirected graph |
| 17 | linear convergence | high probability |
| 18 | real world | special case |
| 19 | machine learning | shortest path |
| 20 | stochastic gradient | fixed parameter |
| 21 | linear programming | real world |
| 22 | neural network | maximum degree |
| 23 | convex function | online algorithm |
| 24 | closed form | independent set |
| 25 | continuous time | vertex cover |
| 26 | global convergence | query time |
| 27 | integer linear | approximation guarantee |
| 28 | error bound | vertex set |
| 29 | linear program | bipartite graph |
| 30 | fixed point | np complete |
| 31 | mean field | spanning tree |
| 32 | optimization algorithm | approximation scheme |
| 33 | differential equation | dynamic programming |
| 34 | optimal transport | approximation factor |
| 35 | feasible set | factor approximation |
| 36 | function value | weighted graph |
| 37 | nonconvex optimization | near linear |
| 38 | decision making | planar graph |
| 39 | line search | parameter tractable |
| 40 | value function | query complexity |
| 41 | discrete time | edge weight |
| 42 | complexity bound | metric space |
| 43 | optimality condition | update time |
| 44 | strong convexity | logarithmic factor |
| 45 | variational inequality | matching lower |
| 46 | special case | time complexity |
| 47 | stochastic optimization | exponential time |
| 48 | convex objective | uniformly random |
| 49 | data driven | vertex graph |
| 50 | high dimensional | matrix multiplication |
| 51 | oracle complexity | competitive algorithm |
| 52 | convergence analysis | greedy algorithm |
| 53 | dynamical system | exact algorithm |
| 54 | least square | parameterized complexity |
| 55 | smooth convex | streaming algorithm |
| 56 | constrained optimization | deterministic polynomial |
| 57 | polynomial time | optimal solution |
| 58 | iteration complexity | linear programming |
| 59 | robust optimization | processing time |
| 60 | finite horizon | unweighted graph |
| 61 | lipschitz continuous | connected component |
| 62 | optimal value | random order |
| 63 | high probability | fine grained |
| 64 | integer programming | minimum cost |
| 65 | computational cost | minimum number |
| 66 | convex set | submodular function |
| 67 | finite dimensional | fully dynamic |
| 68 | nash equilibrium | single source |
| 69 | hilbert space | all pair |
| 70 | np hard | fpt algorithm |
| 71 | objective value | maximum weight |
| 72 | augmented lagrangian | computational complexity |
| 73 | saddle point | constant time |
| 74 | real time | linear program |
| 75 | dynamic programming | free graph |
| 76 | one dimensional | differential privacy |
| 77 | decision process | high dimensional |
| 78 | markov decision | simple graph |
| 79 | linear quadratic | connected graph |
| 80 | bilevel optimization | dominating set |
| 81 | logarithmic factor | local search |
| 82 | low rank | maximum matching |
| 83 | optimization model | bounded degree |
| 84 | optimality gap | completion time |
| 85 | composite optimization | edge insertion |
| 86 | finite time | maximum number |
| 87 | multi objective | polylogarithmic factor |
| 88 | lipschitz continuity | black box |
| 89 | time varying | information theoretic |
| 90 | almost sure | machine learning |
| 91 | gradient based | minimum spanning |
| 92 | last iterate | np hardness |
| 93 | closed loop | one sided |
| 94 | lower level | time hypothesis |
| 95 | proximal gradient | additive error |
| 96 | condition number | fixed number |
| 97 | forward backward | combinatorial optimization |
| 98 | proximal point | known approximation |
| 99 | solution set | minimum weight |
| 100 | distributionally robust | nearest neighbor |

<!-- top100-table:end -->

lower boundに関する論文が増加したことですね。

<!-- Appendixの同期: uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/sync_optimization_words.py -->
<!-- sourceコメントは「フォルダー | 関連する集計語句」を指定する。複数語句はセミコロンで区切る。順位・件数はtop100.csvから取得し、begin/end間を自動生成する。 -->
<!-- optimization-words:source AugmentedLagrangianMethod | augmented lagrangian -->
<!-- optimization-words:source BilevelOptimization | bilevel optimization -->
<!-- optimization-words:source CompetitiveRatio | competitive ratio -->
<!-- optimization-words:source CompositeOptimization | composite optimization -->
<!-- optimization-words:source DifferentialPrivacy | differential privacy -->
<!-- optimization-words:source ExponentialTimeHypothesis | exponential time; time hypothesis -->
<!-- optimization-words:source FineGrainedComplexity | fine grained -->
<!-- optimization-words:source FixedParameterTractability | fixed parameter; parameter tractable; parameterized complexity; fpt algorithm; vertex cover -->
<!-- optimization-words:source FixedPoint | fixed point -->
<!-- optimization-words:source HilbertSpace | hilbert space -->
<!-- optimization-words:source MarkovDecisionProcess | markov decision; decision process -->
<!-- optimization-words:source NashEquilibriumProblem | nash equilibrium -->
<!-- optimization-words:source OptimalTransport | optimal transport -->
<!-- optimization-words:source ProximalGradient | proximal gradient; forward backward -->
<!-- optimization-words:source ProximalPointAlgorithm | proximal point -->
<!-- optimization-words:source PTAS | approximation scheme -->
<!-- optimization-words:source SaddlePointProblem | saddle point -->
<!-- optimization-words:source StreamingAlgorithm | streaming algorithm -->
<!-- optimization-words:source SubmodularFunction | submodular function -->
<!-- optimization-words:source VariationalInequality | variational inequality -->
<!-- optimization-words:source WassersteinDRO | distributionally robust -->
<!-- optimization-words:begin -->

## Appendix: 頻出用語の解説

以下は、[最適化関連の個人的用語集](../20260827_OptimizationWords/README.md)のうち、本記事のTOP100語句に関連する項目をまとめたものである。math.OC、cs.DSの順に、各分野の関連語句の最上位順位に沿って並べる。順位と件数は直近12か月の集計による。

### Fixed Point

math.OC第30位の `fixed point` (125件)に関連する。

文献:

https://iiduka.net/intro/researches/fixedpoint

(飯塚先生のHP)

<!-- ![FixedPoint_iiduka](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedPoint/iiduka.png) -->

https://www.ohmsha.co.jp/book/9784274230066.html

(飯塚先生の著書、7章が不動点近似法で詳しい)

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

### Optimal Transport

math.OC第34位の `optimal transport` (118件)に関連する。

文献:

https://en.wikipedia.org/wiki/Transportation_theory_(mathematics)

https://www.kspub.co.jp/book/detail/5305140.html

(佐藤竜馬さんの『最適輸送の理論とアルゴリズム』、講談社、2023年、機械学習プロフェッショナルシリーズ)
<br>

https://speakerdeck.com/joisino/ji-jie-xue-xi-nimou-bu-ta-miip-mutameno-zui-shi-shu-song-noli-lun-toarugorizumu

(佐藤竜馬さんのスライド)

解説:

最適輸送。一方の分布を他方へ移すときの輸送費用を最小化する。上記のスライドなどが非常に詳しい。

分布ロバスト最適化（DRO）やMean-field optimizationなどで、最適化により根付いた応用がある。

WassersteinDROの節などを参照のこと。

### Variational Inequality

math.OC第45位の `variational inequality` (102件)に関連する。

文献:

https://en.wikipedia.org/wiki/Variational_inequality

https://www.kurims.kyoto-u.ac.jp/coss/coss2019/hayashi-lecture1.pdf

(林俊介先生のスライド)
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

### Nash Equilibrium Problem

math.OC第68位の `nash equilibrium` (88件)に関連する。

文献:

https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1

![NashEquilibriumProblem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=237

(Section 5.2.5: Mixed strategies for matrix gamesあたりなどがやや関連している)

https://palomar.home.ece.ust.hk/papers/2010/ScutariPalomaFacchineiPang_SPMag2010_VI.pdf

(Scutari, G., Palomar, D. P., Facchinei, F. and Pang, J.-S., Convex Optimization, Game Theory, and Variational Inequality Theory, IEEE Signal Processing Magazine, 27(3):35–49, 2010. 以下は「Nash Equilibrium Problems」の定式化からの引用)

![NashEquilibriumProblem_Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Convex-Optimization%2C-Game-Theory%2C-and-Variational-Inequality-Theory-1.png)

![NashEquilibriumProblem_Convex-Optimization,-Game-Theory,-and-Variational-Inequality-Theory-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Convex-Optimization%2C-Game-Theory%2C-and-Variational-Inequality-Theory-2.png)

解説:

ゲーム理論でなじみ深いナッシュ均衡。
意外に最適化と関わりがあり、変分不等式や鞍点問題などに密接する。
上記の定式化では、各プレイヤーが他のプレイヤーの戦略を固定して、自分の目的関数を最小化する。その最適性条件を全プレイヤーについて同時に満たす点が均衡となる。各プレイヤーの実行可能集合が非空の閉凸集合で、目的関数が自分の変数について微分可能かつ凸なら、その最適性条件をまとめて変分不等式として表せる。
あまり詳しくないので、今後追記予定。

### Hilbert Space

math.OC第69位の `hilbert space` (86件)に関連する。

文献:

https://en.wikipedia.org/wiki/Hilbert_space

https://mathlandscape.com/hilbert/

解説:

ヒルベルト空間は、実または複素内積空間であって、さらに内積によって誘導されるノルム $\|x\|=\sqrt{\langle x,x\rangle}$ に関して完備距離空間をなす(Cauchy列が収束する)ものを指す。
要は完備内積空間。

|            | ノルム       | 内積           |
| ---------- | ------------ | -------------- |
| 完備性なし | ノルム空間   | 内積空間       |
| 完備性あり | バナッハ空間 | ヒルベルト空間 |

ヒルベルト空間上での最適化も数多く研究されている。

### Augmented Lagrangian Method

math.OC第72位の `augmented lagrangian` (83件)に関連する。

文献:

https://en.wikipedia.org/wiki/Augmented_Lagrangian_method

![AugmentedLagrangianMethod_Wiki-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AugmentedLagrangianMethod/Wiki-1.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Augmented_Lagrangian_method>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![AugmentedLagrangianMethod_Wiki-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AugmentedLagrangianMethod/Wiki-2.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Augmented_Lagrangian_method>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

拡張ラグランジュ関数法とも。ADMMはこの亜種。

### Saddle-Point Problem

math.OC第73位の `saddle point` (83件)に関連する。

文献:

https://en.wikipedia.org/wiki/Saddle_point

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf

(Boyd, S. and Vandenberghe, L., Convex Optimization, Cambridge University Press, 2004, Section 5.4.2より、鞍点の定義を引用)

![SaddlePointProblem_Convex-Optimization](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SaddlePointProblem/Convex-Optimization.png)

解説:

日本語では鞍点問題。鞍点とは要するに以下のような点のこと。

![SaddlePointProblem_Saddle-Point](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SaddlePointProblem/Saddle-Point.png)

上記にあるConvex Optimizationという教科書の定義を満たす鞍点が存在するとき、

$$
\sup_{z\in Z}\inf_{w\in W}f(w,z)=\inf_{w\in W}\sup_{z\in Z}f(w,z)
$$

が成立しており、いかにもmin-max問題っぽい雰囲気を感じられる。
そして、zero-sum gameのような設定を考えると、互いに相手の戦略に対して最適戦略を選択した結果が鞍点になり、Nash均衡などとの結びつきも理解できる。

### Markov Decision Process

math.OC第77位の `decision process` (78件)、math.OC第78位の `markov decision` (78件)に関連する。

文献:

https://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AB%E3%82%B3%E3%83%95%E6%B1%BA%E5%AE%9A%E9%81%8E%E7%A8%8B

![MarkovDecisionProcess_wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MarkovDecisionProcess/wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AB%E3%82%B3%E3%83%95%E6%B1%BA%E5%AE%9A%E9%81%8E%E7%A8%8B>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Markov Decision Process.svg](<https://commons.wikimedia.org/wiki/File:Markov_Decision_Process.svg>) / waldoalvarez / [CC BY-SA 4.0](<https://creativecommons.org/licenses/by-sa/4.0/>)。

解説:

Markov Processの拡張。行動と報酬が追加されている。
いくつか定義があるようだが、Wikiでは以下の4つ組で定義されている:

- 状態空間S (システムや環境が取り得る状態の全体)
- 行動空間A (通常の状態遷移ではない。行動 $a \in A$ を取ると、次にどの状態へ遷移するか、という確率が変化する。行動と遷移は100%で結びついている訳ではない)
- 遷移関数T (状態 $s_t$ で行動 $a_t$ を取った時に状態 $s_{t+1}$ に遷移するのは何%か? を定める)
- 報酬関数R (いくつか定義があるようだが、状態 $s_t$ で行動 $a_t$ を取った時の期待利得がいくらか。報酬は遷移先ごとに定まる定義もある)

基本的には動的計画法で解くが、線形計画法や混合整数線形計画法で解くこともあるらしく、こちらはより複雑な設定への対処や数学的な理解などが主目的のようである。

### Bilevel Optimization

math.OC第80位の `bilevel optimization` (76件)に関連する。

文献:

https://en.wikipedia.org/wiki/Bilevel_optimization

https://link.springer.com/book/10.1007/978-1-4757-2836-1

(Bard, J. F., Practical Bilevel Optimization: Algorithms and Applications, Springer, 1998. 以下は上位・下位問題の定式化からの引用)

![BilevelOptimization_Practical-Bilevel-Optimization-Algorithms-and-Applications](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/BilevelOptimization/Practical-Bilevel-Optimization-Algorithms-and-Applications.png)

https://qiita.com/wilier/items/02c1d555fb8f0cb49840

(生物学関連の応用例。「細胞成長を目的関数としたときの最適なフラックス分布」を求めているよう。)

解説:

日本語では[2段階最適化](https://aip.riken.jp/uploads/fecafa5af37d3bb3c72bb9f4c133bc89.pdf)や[2段階計画](https://www.ism.ac.jp/~mirai/opta/seminar01.html)、[2レベル計画](https://orsj.org/wp-content/or-archives50/pdf/a_s/1998_156.pdf)と呼ばれているようである。

上記画像のように、上位問題が $x$ を選び、その $x$ に対する下位問題の最適解が $y$ でなければならない。 argminで書かれることもある。

例えばハイパーパラメータ選択では、下位で訓練データに対する損失を最小化するモデルパラメータを選択し、上位で検証データに対する損失を最小化するハイパーパラメータを選択する、などの用例がある。

(一見すると検証データで最適化するなんてダメでは? と思うが、通常のグリッドサーチの代替と考えたり、上位でも正則化を入れたり適切に設計したりして過学習を防げば、自然であろう。)

### Composite Optimization

math.OC第85位の `composite optimization` (74件)に関連する。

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

一方で、必ずしも上記の加法的だけを指すとは限らず、別形式の用例もある。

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

Fully composite optimizationの節も参考のこと。

### Proximal Gradient

math.OC第95位の `proximal gradient` (68件)、math.OC第97位の `forward backward` (67件)に関連する。

文献:

https://en.wikipedia.org/wiki/Proximal_gradient_methods_for_learning

https://doi.org/10.1137/1.9781611974997

(Chapter 10: The Proximal Gradient Method)
<br>

https://qiita.com/hari64/items/f05fea3f9142826c1031

(私の記事)

解説:

日本語では近接勾配。微分可能な凸関数 $f$ と、非滑らかでもよい閉凸関数 $g$ の和を最小化するとき、ある $\lambda>0$ に対して

$$
x_{k+1}=\operatorname{prox}_{\lambda g}\bigl(x_k-\lambda\nabla f(x_k)\bigr)
$$

と更新する。詳しくは[私の記事](https://qiita.com/hari64/items/f05fea3f9142826c1031)などを見て下さい。

### Proximal Point Algorithm

math.OC第98位の `proximal point` (67件)に関連する。

文献:

https://stanford.edu/~boyd/papers/pdf/prox_algs.pdf

https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ProximalGradientMethod.html

解説:

近接点法。凸関数 $f$ の最小化問題を以下の反復で解く:

$$
x_{k+1}=\mathop{\mathrm{prox}}_{\lambda_k f}(x_k) =\mathop{\mathrm{argmin}}_x
\left\{f(x)+\frac{1}{2\lambda_k}\|x-x_k\|^2\right\}, \qquad \lambda_k>0.
$$

$f$ が微分可能な場合、$x_{k+1} = x_k-\lambda_k\nabla f(x_{k+1})$ という陰的な更新になる。

Proximal Gradient Descentは、$f+g$ に対して、

$$
x_{k+1}=\mathop{\mathrm{prox}}_{\lambda_k g}(x_k-\lambda_k\nabla f(x_k)), \qquad \lambda_k>0.
$$

としていたので、それと比べると分かりやすい。要は $f=0$ の場合にあたる。

### Wasserstein DRO

math.OC第100位の `distributionally robust` (65件)に関連する。

文献:

https://arxiv.org/pdf/2608.18123

![WassersteinDRO_Learning-the-Center-and-Radius-of-Wasserstein-Ambiguity-Sets-for-Data-Driven-Decision-Making](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Learning-the-Center-and-Radius-of-Wasserstein-Ambiguity-Sets-for-Data-Driven-Decision-Making.png)

https://doi.org/10.1007/s10107-017-1172-1

(上記の Esfahani and Kuhn (2018) にあたる)

Mohajerin Esfahani, P., Kuhn, D. Data-driven distributionally robust optimization using the Wasserstein metric: performance guarantees and tractable reformulations. Math. Program. 171, 115–166 (2018). https://doi.org/10.1007/s10107-017-1172-1

(この論文はOpen Access、[CC BY 4.0](http://creativecommons.org/licenses/by/4.0/))

![WassersteinDRO_Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-1.png)

![WassersteinDRO_Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-2.png)

![WassersteinDRO_Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-3](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/WassersteinDRO/Data-driven-distributionally-robust-optimization-using-the-Wasserstein-metric-3.png)

解説:

Wasserstein DROは、経験分布などを中心、Wasserstein距離を半径とする分布の曖昧性集合を考え、その中の最悪分布に対して意思決定を最適化する手法。
頑健性があって偉い。

### Competitive Ratio

cs.DS第9位の `competitive ratio` (175件)に関連する。

文献:

https://en.wikipedia.org/wiki/Competitive_analysis_(online_algorithm)

https://en.wikipedia.org/wiki/Ski_rental_problem

https://www.kurims.kyoto-u.ac.jp/coss/coss2021/kawase-lecture.pdf

(河瀬康志先生の発表資料、以下の説明はこちらに基づく)

解説:

最小化問題について、個別のインスタンスに対する競合比は、入力列 $\sigma$、オンラインアルゴリズム $\mathrm{ALG}$, 最適オフラインアルゴリズム $\mathrm{OPT}$ に対し、出力の目的関数値の比として定義され、一般的な競合比は、そのsupとして定義される:

$$
\sup_\sigma \frac{\mathrm{obj}(\mathrm{ALG}(\sigma))}{\mathrm{obj}(\mathrm{OPT}(\sigma))}.
$$

上記のWikipediaにもある、Ski Rental Problemを見ると、その意味が分かりやすい。

スキーに何回行くか分からない状況で、スキー板を買うかレンタルするか、決定したい。
レンタルすると1回にあたり1万円で、買うと5万円かかる。
任意の決定的アルゴリズムは、$\ell$ を正の整数または $+\infty$ として、$\ell-1$ 回目までレンタルし、$\ell$ 回目に購入する、という戦略で記述できる($\ell=+\infty$ は購入せずレンタルし続ける戦略)。
この時、各 $\sigma$ は、スキーに何回行くか? という情報 $k$ を含むインスタンスであり、$1 \leq k < \infty$ とする。
最適オフラインアルゴリズムでは、$k < 5$ のときに毎回レンタルし、$k \geq 5$ のときに最初から購入すればよく、目的関数値は $\min(k, 5)$ となる。
$\ell<+\infty$ なら最悪なのは $k=\ell$ の場合なので、競合比とその下界は次のように計算できる($\ell=+\infty$ の場合の競合比は $+\infty$):

$$
\sup_{k \geq 1} \frac{\mathrm{obj}(\mathrm{ALG}(k))}{\mathrm{obj}(\mathrm{OPT}(k))} = \frac{(\ell-1) + 5}{\min(\ell, 5)} \geq \frac{9}{5} = 1.8.
$$

実際、4回目までレンタルし、5回目に購入する戦略をとると、競合比は1.8となり、これが最適戦略である。

こういった競合比の考え方は、各種のオンラインアルゴリズムの解析で用いられている。

### Fixed-Parameter Tractability

cs.DS第20位の `fixed parameter` (112件)、cs.DS第25位の `vertex cover` (92件)、cs.DS第39位の `parameter tractable` (71件)、cs.DS第54位の `parameterized complexity` (57件)、cs.DS第70位の `fpt algorithm` (45件)に関連する。

文献:

https://en.wikipedia.org/wiki/Parameterized_complexity

解説:

具体例として、頂点被覆問題を考える。頂点数 $n$ の無向グラフに対し、高々 $k$ 個の頂点を選び、すべての辺の少なくとも一方の端点を選択できるかを判定したい。

この問題はNP完全であり、素朴な全探索では $\binom{n}{k}$ 通りの候補を調べる必要がある。青が選択した $k$ 頂点、オレンジが被覆されていない辺、緑が正解を表す。

![FixedParameterTractability_vertex_cover_exhaustive](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedParameterTractability/vertex_cover_exhaustive.png)

しかし、$k$ が十分小さい場合は効率的に解ける。未被覆の辺に着目すると、その両端の少なくとも一方は必ず選ぶ必要があるので場合分け出来る。下図では黒く太く描画した辺で場合分けをしている。探索木の深さは高々 $k$ なので、計算量は高々 $\mathcal{O}(2^k n^2)$ となる。

![FixedParameterTractability_vertex_cover_branching](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedParameterTractability/vertex_cover_branching.png)

この問題より、単に問題の入力サイズ $n$ だけに着目すると難しいが、その問題が持つパラメータ $k$ が十分小さい固定値だと、効率的に解ける、特に、$n$ の指数が $k$ に依存しないことがあると分かる。
このようなパラメータに着目する計算量理論をParameterized Complexityと呼ぶ。

特に、[計算可能関数](https://ja.wikipedia.org/wiki/%E8%A8%88%E7%AE%97%E5%8F%AF%E8%83%BD%E9%96%A2%E6%95%B0) $f$ を用いて、$f(k) n^{\mathcal{O}(1)}$ 時間で解けるならFixed Parameter Tractableといい、このようなパラメータ化問題のクラスをFPTと呼ぶ。

### PTAS

cs.DS第32位の `approximation scheme` (83件)に関連する。

文献:

https://en.wikipedia.org/wiki/Polynomial-time_approximation_scheme

https://dl.acm.org/doi/10.1145/290179.290180

(Arora, S., Polynomial Time Approximation Schemes for Euclidean Traveling Salesman and Other Geometric Problems, Journal of the ACM, 45(5):753–782, 1998. 以下はIntroductionのアルゴリズム概要からの引用)

![PTAS_Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems.png)

![PTAS_Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2.png)

解説:

多項式時間近似スキーム(Polynomial-Time Approximation Scheme)。近似アルゴリズムの一種。

Wikiの説明の通りで、任意の $\epsilon > 0$ に対して、近似比 $1 + \epsilon$ の近似解を多項式時間で求めるアルゴリズムが存在することをいう。

ただし、PTASは、問題の大きさ $n$ の多項式時間であることが必須だが、その指数に $\epsilon$ が含まれてもよい。なので、$\mathcal{O}(n^{1/\epsilon})$ などでも許される。

1998年と大分古典的な結果だが、固定次元のユークリッド距離における巡回セールスマン問題は、PTASを持つ。上の引用では、空間を四分木のように分割し、各境界を横切る回数と位置を制限することで、動的計画法で扱う状態数を抑えている。近似誤差と次元を固定すれば、この状態数を抑えた探索が入力サイズの多項式時間で行える。知らない結果すぎる……

### Exponential Time Hypothesis

cs.DS第47位の `exponential time` (63件)、cs.DS第94位の `time hypothesis` (37件)に関連する。

文献:

https://en.wikipedia.org/wiki/Exponential_time_hypothesis

https://doi.org/10.1006/jcss.2000.1727

解説:

指数時間仮説、ETHとも。
$n$ 変数の3-SATについて、ある定数 $c>0$ が存在し、$O(2^{cn})$ 時間のアルゴリズムが存在しないという仮説。
したがって、ETHの下では $2^{o(n)}$ 時間の3-SATアルゴリズムも存在しない。
もしこれが正しければ、$P\ne NP$ が示される。

関連するStrong Exponential Time Hypothesis (SETH) は、任意の $\varepsilon>0$ に対し、ある節幅 $k$ の $k$-SATが $O((2-\varepsilon)^n)$ 時間では解けない、というより強い仮説。

2026年現在、反証が主張されており、3-SATを決定論的な $2^{o(n)}$ 時間で解くアルゴリズムを与えられるとされている。
正しければSETHも偽になるが、$\mathrm P=\mathrm{NP}$ の解決ではないので注意。

### Streaming Algorithm

cs.DS第55位の `streaming algorithm` (56件)に関連する。

文献:

https://en.wikipedia.org/wiki/Streaming_algorithm

https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm

解説:

ストリーミングアルゴリズム。
順に到着する大量のデータを、全体を保存せず、限られた記憶量で処理する。
通常は一回、あるいは少数回の走査で、最後に必要な統計量などを出力する。

例えば平均値を求める場合、総和と件数だけを保持すればよい。
競プロ文脈だと、[Boyer–Moore majority vote algorithm](https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm)が有名かも(主観)。

### Fine-Grained Complexity

cs.DS第63位の `fine grained` (48件)に関連する。

文献:

https://en.wikipedia.org/wiki/Fine_grained_complexity

https://doi.org/10.1109/FOCS.2010.67

(Vassilevska Williams, V. and Williams, R., Subcubic Equivalences Between Path, Matrix and Triangle Problems, FOCS, 2010。最短路・行列・三角形問題の間で、真に劣三乗時間への改善が連動することを示した基礎論文)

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

### Submodular Function

cs.DS第66位の `submodular function` (47件)に関連する。

文献:

https://ja.wikipedia.org/wiki/%E5%8A%A3%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%A9%E9%96%A2%E6%95%B0

![SubmodularFunction_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SubmodularFunction/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E5%8A%A3%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%A9%E9%96%A2%E6%95%B0>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://tasusu.hatenablog.com/entry/2015/12/01/000608

(プリキュアで学ぶ劣モジュラ関数、ふざけたタイトルだが、めちゃくちゃ有名)

解説:

劣モジュラ関数は、離散版の凸関数とも言われる。
グラフのカット関数、行列の列の部分集合に対する階数関数、Shannonのエントロピー関数などが具体例。
なお、通常の利得ゲームの定義では、凸ゲームの特性関数は劣モジュラではなく優モジュラである([参考: Section 2](https://link.springer.com/article/10.1007/s10479-024-06082-6))。

劣モジュラ関数最小化問題も考えられて、最小カット問題が代表例。
解法としては、楕円体法を用いた多項式時間アルゴリズムや組合せ的解法、切除平面法を用いた解法などが知られている。

以上は、資料へのリンクは存在しないものの、MATCHA第2回研究会における水谷隆平さんの講演資料を参照させて頂いた。

### Differential Privacy

cs.DS第76位の `differential privacy` (41件)に関連する。

文献:

https://en.wikipedia.org/wiki/Differential_privacy

https://en.wikipedia.org/wiki/Local_differential_privacy

https://en.wikipedia.org/wiki/Randomized_response

https://arxiv.org/abs/0903.4510

https://www.cs.ucdavis.edu/~franklin/ecs289/2010/dwork_2008.pdf

(Dwork, C., Differential Privacy: A Survey of Results, TAMC 2008, LNCS 4978:1–19. 以下はDefinition 1より引用)

![DifferentialPrivacy_Differential-Privacy-A-Survey-of-Results](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/DifferentialPrivacy/Differential-Privacy-A-Survey-of-Results.png)

解説:

Differential Privacyというのがあり、これはデータのプライバシーを守りながら統計的処理を行うフレームワークのこと。

Randomized Response (確率的応答法)が代表例。
正直には答えにくいアンケートを行う。
回答者は質問者に見えないところで、公平なコインを投げる。
表なら、正直に答える。裏なら、もう一度公平なコインを投げ、その表裏でYes/Noを選ぶ。
真の回答と同じ回答をする確率は $3/4$、反対の回答をする確率は $1/4$ となるので、どちらの回答からも真の回答を確定できない。
この方法は $\varepsilon=\log 3$ の局所差分プライバシーを満たす([Dwork and Roth, The Algorithmic Foundations of Differential Privacy, Section 3.2](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf))。

これに似たような話を、最適化で行う。データに紐づくプライバシーを守りながら、最適化を行う。

<!-- optimization-words:end -->

## Appendix: Lower Boundに関する話題

math.OCでは、要旨に`lower bound`を含む論文が362件に増えた。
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

同じlower boundでも、評価する量や役割は異なる。
[高階の滑らかさと一様凸性の次数が一致する場合の下界](https://arxiv.org/abs/2611.05527)は、
決定論的手法の問合せ数について既存の上界に一致する下界を示す。
[相対勾配誤差がある場合の下界](https://arxiv.org/abs/2611.38643)は、
線形包条件の下で、条件数と誤差の大きさが加速収束に与える制約を調べる。
一方、[混合整数線形計画の実行不能部分系に関する下界](https://arxiv.org/abs/2611.39046)は、
必要な制約などの最小個数を下から評価し、得られた部分系の最小性を検証するためのものである。
