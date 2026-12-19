# Q. 2026年の最適化論文の要旨に最も多く出てきたキーワードは?

本記事は、[数理最適化 Advent Calendar 2026](https://qiita.com/advent-calendar/2026/mathematical-optimization) の18日目の記事です。

## 導入

数理最適化は、数学上の理論としての最適化を主に指し、実用的な道具としても活躍する一方で、基礎的な研究分野としても発展しています。2026年、研究分野としての数理最適化では、どのようなことが話題になっていたのでしょうか。

一部は専門的ですが、分野外の方や文系の方でも基本的には読めることを目指しています。面白いと思って頂ければ幸いです。

## 方法

最適化研究における話題を調べる為、近年の論文を収集し、その要旨を分析しました。おおまかに、数理最適化は

- 連続最適化 (変数が実数 $\mathbb{R}$ など、連続値を取る最適化問題)
- 離散最適化 (変数が整数 $\mathbb{Z}$ など、離散値を取る最適化問題)

に大別されます。

一部の方はご存じかも知れませんが、理系の理論的な論文の殆どは、[arXiv](https://arxiv.org/)と呼ばれるサイトにまずはアップロードされます。そして、これらの分野は[arXivの分類](https://arxiv.org/category_taxonomy)で言うと、

- 連続最適化: [math.OC](https://arxiv.org/list/math.OC/recent) (mathematics > Optimization and Control)
- 離散最適化: [cs.DS](https://arxiv.org/list/cs.DS/recent) (computer science > Data Structures and Algorithms)

に基本的に対応します。前者については、制御の論文も含まれ、もちろん重要分野ですが、本記事では最適化に焦点を当てるために除外させて頂きました。後者については、いわゆるデータ構造の論文も含まれ、最適化とは言いにくい重要分野ですが、少数だったので今回はそのまま集計しました。

その上で、まずは月毎の論文本数を調べます。

また、具体的な傾向を見る為に、直近1年間の論文の要旨(abstract)に出てくる隣接2単語(2-gram)を集め、その隣接2単語が要旨に含まれている論文の件数に応じてランキングを作成します。隣接2単語とは、例えば "The quick brown fox" という文章では、"The quick", "quick brown", "brown fox" の3つです。

なお、解析の詳細に関しては以下をご覧ください。単数形と複数形を揃えるなどの前処理をしたり、"of the" や "this paper" などの一般的な表現や意味の薄い語句を手動で取り除いたりしました。

<details>
<summary>詳細</summary>

今回はarXiv APIを使い、[利用規約](https://info.arxiv.org/help/api/tou.html)に則り解析を行いました。
なお、利用したコードは[こちらのレポジトリ](https://github.com/HirokiHamaguchi/QiitaArticles/tree/main/20261299_arXivTrend2026)にあります。

対象論文は、UTCで2020年1月1日から2026年11月30日までにarXivへ初版が投稿された論文のうち、主分類がmath.OCまたはcs.DSなものです。
題名と要旨には初版ではなく、2026年12月18日に取得した版のものを用いました。トレンド分析としては悪手かも知れませんが、誤植修正の可能性を考慮すると、最新版の方が適していると考えたためです。
語句の比較には直近12か月として2025年12月〜2026年11月を、前年同期として2024年12月〜2025年11月を用いました。
なので、正確には2026年のトレンドというより、直近1年のトレンド、ということになりますが、アドベントカレンダーの性質上ご了承ください。

先述の通り、math.OCには最適化と制御の両分野が含まれます。
そのため、以下の語句のいずれかが題名または要旨に含まれる論文を、制御の論文として集計対象から除外しました。
ここでは;で区切りを示しています。

```txt
optimal control; stochastic control; feedback control; model predictive control;
control system; control theory; controller; controllability; observability;
stabilization; stabilisation; hamilton jacobi bellman; hjb; linear quadratic regulator;
```

2-gramのランキングに関しては、その語句が少なくとも1回はその要旨に現れる直近12か月の論文数を、以下の手順で数えたのち、同数の場合は辞書順としてランク付けしました。
まず、以下のような前処理を行いました。

1. 文字列をUnicodeの[NFKC](https://ja.wikipedia.org/wiki/Unicode%E6%AD%A3%E8%A6%8F%E5%8C%96)で正規化し、英字の大文字と小文字を区別しない形にそろえる。ダッシュとアポストロフィの表記揺れも統一する。
2. LaTeX形式のインライン数式と別行立ての数式を除き、残ったLaTeXコマンドも区切りとして扱う。ピリオド、疑問符、感嘆符、セミコロン、コロン、空行でも区切る。
3. 各区間から、文字または数字が連続する部分を単語として取り出す。単語内部のハイフンとアポストロフィは保持するが、英字間のハイフンは単語の区切りに変換する。例えば `primal-dual` と `primal dual` は同じ形になる。
4. 否定の接頭辞 `non-` と、独立した `non` に続く語は結合する。例えば `non-convex` と `non convex` はともに `nonconvex` とする。
5. いくつかの条件の下、以下の規則で単複形を統合する。
   - 3文字以下の単語と、次の例外語は変更しない: `adams`、`analysis`、`axes`、`bases`、`basis`、`bias`、`chaos`、`dynamics`、`economics`、`lens`、`mathematics`、`mechanics`、`news`、`physics`、`series`、`species`、`statistics`。
   - 不規則な形は次のように置換する: `analyses` → `analysis`、`hypotheses` → `hypothesis`、`matrices` → `matrix`、`indices` → `index`、`vertices` → `vertex`。
   - 5文字以上で末尾が `ies` の語は、その部分を `y` に置き換える。
   - 末尾が `sses`、`ches`、`shes`、`xes`、`zzes` のいずれかである語は、末尾の `es` を取り除く。
   - それ以外で末尾が `s` である語は、末尾が `ss`、`us`、`is`、`ics` の場合を除き、最後の `s` を取り除く。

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

さらに、以下も手動で例外扱いにしています。学問的な意味が薄い表現だと考えたためです。
とはいえ、どこで線引きするかは難しく、やや恣意的な判断であった可能性を否めないことは、ここに記させて頂きます……。
ここでも;で区切りを示しています。

```txt
across all; algorithm achieve; algorithm achieving; algorithm based; algorithm must;
algorithm parameterized; algorithm run; algorithm running; algorithm use; almost sure;
based algorithm; based optimization; best known; best possible; bound hold;
bound showing; bound up; case time; computational efficiency; efficient algorithm;
et al; even if; even when; extensively studied; finite number; finitely many; hard even;
hard when; high quality; hold even; improving upon; independent interest; input graph;
known algorithm; known bound; known lower; known upper; last iterate; least one;
long standing; mild assumption; more generally; no polynomial; o n; one sided;
open question; optimal up; order oracle; per iteration; prior work;
programming algorithm; remained open; rule out; sequence generated;
sufficient condition; technical contribution; time algorithm; time approximation;
time bound; time per; time when; total number; trade off; uniformly bounded;
uniformly over; well known; well studied; when parameterized; wide range; widely used;
```

</details>

さて、2026年の最適化論文の要旨に最も多く出てきたキーワードは何でしょうか。ちょっぴり意外な用語ですが、是非予想してみてください。

## 結果

では、結果を示します。

### 月別件数

まず、月別の論文件数を以下に示します。特に今年の9月あたりから急激に投稿数が増え始めていることが顕著に分かりますね。

![math.OC 月別件数](results/2026-11-rolling12-math-oc/overview/corpus_volume.png)

![cs.DS 月別件数](results/2026-11-rolling12-cs-ds/overview/corpus_volume.png)

### 直近のTOP30の変化

次に、隣接2単語(2-gram)に関する件数ランキングのTOP30と、前年同期との変化を示します。

![math.OC TOP30](results/2026-11-rolling12-math-oc/overview/selected_changes_top30.png)

![cs.DS TOP30](results/2026-11-rolling12-cs-ds/overview/selected_changes_top30.png)

という訳で、連続最適化では `convergence rate` が、離散最適化では `lower bound` が1位でした。`lower bound`は連続最適化でも2位ですし、合計すると今回の調査では `lower bound` が最も多く出現したキーワードということになります。

:::note info
A. あくまで論文本数で言えば、1位は`lower bound`
:::

前年同期との伸び幅でも、圧倒的ですね。ただし、これはあくまで「最も多く出てきたキーワード」であって、「最もメジャーな研究対象」ではないことに注意して下さい。後ほど解説しますが、`lower bound`は、2026年現在でもマイナー寄りの研究対象だとは思います。この点についても、後ほど詳述させてください。

また、前年同期と比べると、`real world` や `machine learning` が減っているのが目立つのは示唆的だなぁという感じです。

### TOP100一覧

結果の最後として、各分類のTOP100までの語句を表形式で並べます。

皆さんの予想したキーワードは含まれていましたでしょうか?含まれていたとしたら、第何位だったでしょう。

この表には、[数理最適化用語集](https://www.msi.co.jp/solution/nuopt/docs/glossary/index.html)か、[Wikipedia](https://ja.wikipedia.org/wiki)へのリンクを付与しています。迷うものも多かったですが、適切だと思うものを一つ選びました。いくつかの用語は後述でも解説しています。

<!-- 表の更新: uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/update_top100_table.py -->
<!-- top100-table:begin -->

| 順位 | math.OC | cs.DS |
| ---: | --- | --- |
| 1 | [convergence rate](https://en.wikipedia.org/wiki/Rate_of_convergence) | [lower bound](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LowerBound.html) |
| 2 | [lower bound](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LowerBound.html) | [polynomial time](https://ja.wikipedia.org/wiki/多項式時間) |
| 3 | [mixed integer](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/MixedIntegerProgrammingProblem.html) | [worst case](https://en.wikipedia.org/wiki/Best,_worst_and_average_case) |
| 4 | [objective function](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ObjectiveFunction.html) | [approximation algorithm](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ApproximateMethods.html) |
| 5 | [second order](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/NewtonsMethod.html) | [running time](https://en.wikipedia.org/wiki/Time_complexity) |
| 6 | [large scale](https://ja.wikipedia.org/wiki/スケーラビリティ) | [upper bound](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/UpperBound.html) |
| 7 | [strongly convex](https://ja.wikipedia.org/wiki/凸関数#強凸関数) | [np hard](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/NP-hardness.html) |
| 8 | [worst case](https://en.wikipedia.org/wiki/Best,_worst_and_average_case) | [randomized algorithm](https://ja.wikipedia.org/wiki/乱択アルゴリズム) |
| 9 | [gradient descent](https://ja.wikipedia.org/wiki/最急降下法) | [competitive ratio](https://en.wikipedia.org/wiki/Competitive_analysis_%28online_algorithm%29) |
| 10 | [upper bound](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/UpperBound.html) | [data structure](https://ja.wikipedia.org/wiki/データ構造) |
| 11 | [convex optimization](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ConvexProgrammingProblem.html) | [deterministic algorithm](https://en.wikipedia.org/wiki/Deterministic_algorithm) |
| 12 | [primal dual](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/Primal-DualInteriorPointMethod.html) | [constant factor](https://en.wikipedia.org/wiki/Time_complexity) |
| 13 | [stationary point](https://en.wikipedia.org/wiki/Stationary_point) | [linear time](https://en.wikipedia.org/wiki/Time_complexity) |
| 14 | [optimal solution](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/OptimalSolution.html) | [approximation ratio](https://en.wikipedia.org/wiki/Approximation_algorithm) |
| 15 | [convergence guarantee](https://en.wikipedia.org/wiki/Rate_of_convergence) | [directed graph](https://ja.wikipedia.org/wiki/グラフ理論) |
| 16 | [step size](https://en.wikipedia.org/wiki/Learning_rate) | [undirected graph](https://ja.wikipedia.org/wiki/グラフ理論) |
| 17 | [real world](https://ja.wikipedia.org/wiki/応用数学) | [high probability](https://en.wikipedia.org/wiki/With_high_probability) |
| 18 | [linear convergence](https://en.wikipedia.org/wiki/Rate_of_convergence) | [special case](https://en.wikipedia.org/wiki/Special_case) |
| 19 | [machine learning](https://ja.wikipedia.org/wiki/機械学習) | [shortest path](https://ja.wikipedia.org/wiki/最短経路問題) |
| 20 | [stochastic gradient](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/StochasticGradientDescent.html) | [fixed parameter](https://en.wikipedia.org/wiki/Parameterized_complexity) |
| 21 | [convex function](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ConvexFunction.html) | [real world](https://ja.wikipedia.org/wiki/応用数学) |
| 22 | [linear programming](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LinearProgrammingProblem.html) | [online algorithm](https://ja.wikipedia.org/wiki/オンラインアルゴリズム) |
| 23 | [neural network](https://ja.wikipedia.org/wiki/ニューラルネットワーク#機械学習) | [maximum degree](https://ja.wikipedia.org/wiki/次数_%28グラフ理論%29) |
| 24 | [closed form](https://ja.wikipedia.org/wiki/閉形式) | [independent set](https://ja.wikipedia.org/wiki/独立集合) |
| 25 | [continuous time](https://en.wikipedia.org/wiki/Discrete_time_and_continuous_time) | [vertex cover](https://ja.wikipedia.org/wiki/頂点被覆) |
| 26 | [global convergence](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/GlobalConvergence.html) | [query time](https://en.wikipedia.org/wiki/Dynamic_problem_%28algorithms%29) |
| 27 | [integer linear](https://en.wikipedia.org/wiki/Integer_programming) | [approximation scheme](https://ja.wikipedia.org/wiki/多項式時間近似スキーム) |
| 28 | [error bound](https://en.wikipedia.org/wiki/Łojasiewicz_inequality) | [approximation guarantee](https://en.wikipedia.org/wiki/Approximation_algorithm) |
| 29 | [fixed point](https://ja.wikipedia.org/wiki/不動点) | [bipartite graph](https://ja.wikipedia.org/wiki/2部グラフ) |
| 30 | [linear program](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LinearProgrammingProblem.html) | [np complete](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/NP-completeness.html) |
| 31 | [mean field](https://ja.wikipedia.org/wiki/平均場ゲーム理論) | [vertex set](https://ja.wikipedia.org/wiki/グラフ理論) |
| 32 | [optimization algorithm](https://ja.wikipedia.org/wiki/数理最適化) | [spanning tree](https://ja.wikipedia.org/wiki/全域木) |
| 33 | [differential equation](https://ja.wikipedia.org/wiki/微分方程式) | [dynamic programming](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/DynamicProgramming.html) |
| 34 | [optimal transport](https://en.wikipedia.org/wiki/Optimal_transport) | [near optimal](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ApproximateMethods.html) |
| 35 | [feasible set](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/FeasibleRegion.html) | [factor approximation](https://en.wikipedia.org/wiki/Approximation_algorithm) |
| 36 | [function value](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ObjectiveFunction.html) | [approximation factor](https://en.wikipedia.org/wiki/Approximation_algorithm) |
| 37 | [nonconvex optimization](https://en.wikipedia.org/wiki/Global_optimization) | [planar graph](https://ja.wikipedia.org/wiki/平面グラフ) |
| 38 | [value function](https://en.wikipedia.org/wiki/Value_function) | [weighted graph](https://ja.wikipedia.org/wiki/グラフ理論) |
| 39 | [decision making](https://ja.wikipedia.org/wiki/意思決定) | [near linear](https://en.wikipedia.org/wiki/Time_complexity) |
| 40 | [discrete time](https://en.wikipedia.org/wiki/Discrete_time_and_continuous_time) | [parameter tractable](https://en.wikipedia.org/wiki/Parameterized_complexity) |
| 41 | [line search](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LineSearchMethod.html) | [query complexity](https://en.wikipedia.org/wiki/Query_complexity) |
| 42 | [strong convexity](https://ja.wikipedia.org/wiki/凸関数#強凸関数) | [metric space](https://ja.wikipedia.org/wiki/距離空間) |
| 43 | [complexity bound](https://ja.wikipedia.org/wiki/計算複雑性理論) | [time complexity](https://en.wikipedia.org/wiki/Time_complexity) |
| 44 | [special case](https://en.wikipedia.org/wiki/Special_case) | [edge weight](https://ja.wikipedia.org/wiki/グラフ理論) |
| 45 | [optimality condition](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/Karush-Kuhn-TuckerCondition.html) | [update time](https://en.wikipedia.org/wiki/Dynamic_problem_%28algorithms%29) |
| 46 | [variational inequality](https://en.wikipedia.org/wiki/Variational_inequality) | [logarithmic factor](https://en.wikipedia.org/wiki/Time_complexity) |
| 47 | [oracle complexity](https://en.wikipedia.org/wiki/Information-based_complexity) | [matching lower](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LowerBound.html) |
| 48 | [convex objective](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ConvexFunction.html) | [vertex graph](https://ja.wikipedia.org/wiki/グラフ理論) |
| 49 | [smooth convex](https://ja.wikipedia.org/wiki/凸関数) | [exponential time](https://en.wikipedia.org/wiki/Time_complexity) |
| 50 | [stochastic optimization](https://en.wikipedia.org/wiki/Stochastic_optimization) | [uniformly random](https://ja.wikipedia.org/wiki/一様分布) |
| 51 | [convergence analysis](https://en.wikipedia.org/wiki/Rate_of_convergence) | [competitive algorithm](https://en.wikipedia.org/wiki/Competitive_analysis_%28online_algorithm%29) |
| 52 | [high dimensional](https://ja.wikipedia.org/wiki/次元) | [matrix multiplication](https://ja.wikipedia.org/wiki/行列の乗法) |
| 53 | [least square](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LeastSquaresMethod.html) | [greedy algorithm](https://ja.wikipedia.org/wiki/貪欲法) |
| 54 | [dynamical system](https://ja.wikipedia.org/wiki/力学系) | [exact algorithm](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ExactSolutionMethod.html) |
| 55 | [polynomial time](https://ja.wikipedia.org/wiki/多項式時間) | [parameterized complexity](https://en.wikipedia.org/wiki/Parameterized_complexity) |
| 56 | [finite horizon](https://en.wikipedia.org/wiki/Optimal_control) | [streaming algorithm](https://en.wikipedia.org/wiki/Streaming_algorithm) |
| 57 | [constrained optimization](https://en.wikipedia.org/wiki/Constrained_optimization) | [optimal solution](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/OptimalSolution.html) |
| 58 | [data driven](https://en.wikipedia.org/wiki/Data-driven_model) | [processing time](https://en.wikipedia.org/wiki/Single-machine_scheduling) |
| 59 | [high probability](https://en.wikipedia.org/wiki/With_high_probability) | [linear programming](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LinearProgrammingProblem.html) |
| 60 | [optimal value](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/OptimalSolution.html) | [deterministic polynomial](https://ja.wikipedia.org/wiki/多項式時間) |
| 61 | [lipschitz continuous](https://ja.wikipedia.org/wiki/リプシッツ連続) | [unweighted graph](https://ja.wikipedia.org/wiki/グラフ理論) |
| 62 | [robust optimization](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/RobustOptimization.html) | [connected component](https://ja.wikipedia.org/wiki/連結グラフ) |
| 63 | [iteration complexity](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/IterationCount.html) | [minimum number](https://ja.wikipedia.org/wiki/頂点被覆) |
| 64 | [computational cost](https://ja.wikipedia.org/wiki/計算複雑性理論) | [random order](https://en.wikipedia.org/wiki/Random_permutation) |
| 65 | [convex set](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ConvexSet.html) | [fine grained](https://en.wikipedia.org/wiki/Fine-grained_reduction) |
| 66 | [nash equilibrium](https://ja.wikipedia.org/wiki/ナッシュ均衡) | [minimum cost](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/MinimumCostFlowProblem.html) |
| 67 | [finite dimensional](https://ja.wikipedia.org/wiki/次元) | [submodular function](https://ja.wikipedia.org/wiki/劣モジュラ関数) |
| 68 | [integer programming](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/IntegerProgrammingProblem.html) | [maximum weight](https://en.wikipedia.org/wiki/Maximum_weight_matching) |
| 69 | [hilbert space](https://ja.wikipedia.org/wiki/ヒルベルト空間) | [fully dynamic](https://en.wikipedia.org/wiki/Dynamic_problem_%28algorithms%29#Special_cases) |
| 70 | [np hard](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/NP-hardness.html) | [single source](https://ja.wikipedia.org/wiki/最短経路問題) |
| 71 | [objective value](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ObjectiveFunction.html) | [all pair](https://ja.wikipedia.org/wiki/最短経路問題) |
| 72 | [augmented lagrangian](https://ja.wikipedia.org/wiki/拡張ラグランジュ関数法) | [fpt algorithm](https://en.wikipedia.org/wiki/Parameterized_complexity) |
| 73 | [real time](https://ja.wikipedia.org/wiki/リアルタイムシステム) | [linear program](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LinearProgrammingProblem.html) |
| 74 | [saddle point](https://ja.wikipedia.org/wiki/鞍点) | [computational complexity](https://ja.wikipedia.org/wiki/計算複雑性理論) |
| 75 | [logarithmic factor](https://en.wikipedia.org/wiki/Time_complexity) | [constant time](https://en.wikipedia.org/wiki/Time_complexity) |
| 76 | [one dimensional](https://ja.wikipedia.org/wiki/次元) | [free graph](https://en.wikipedia.org/wiki/Forbidden_graph_characterization) |
| 77 | [decision process](https://ja.wikipedia.org/wiki/マルコフ決定過程) | [differential privacy](https://en.wikipedia.org/wiki/Differential_privacy) |
| 78 | [linear quadratic](https://en.wikipedia.org/wiki/Linear–quadratic_regulator) | [high dimensional](https://ja.wikipedia.org/wiki/次元) |
| 79 | [markov decision](https://ja.wikipedia.org/wiki/マルコフ決定過程) | [simple graph](https://ja.wikipedia.org/wiki/グラフ理論) |
| 80 | [dynamic programming](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/DynamicProgramming.html) | [connected graph](https://ja.wikipedia.org/wiki/連結グラフ) |
| 81 | [low rank](https://ja.wikipedia.org/wiki/行列の階数) | [maximum number](https://en.wikipedia.org/wiki/Maximum_cardinality_matching) |
| 82 | [optimization model](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/Modeling.html) | [dominating set](https://en.wikipedia.org/wiki/Dominating_set) |
| 83 | [bilevel optimization](https://en.wikipedia.org/wiki/Bilevel_optimization) | [local search](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/LocalSearch.html) |
| 84 | [multi objective](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/MultiobjectiveOptimization.html) | [maximum matching](https://ja.wikipedia.org/wiki/マッチング_%28グラフ理論%29) |
| 85 | [near optimal](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ApproximateMethods.html) | [polylogarithmic factor](https://en.wikipedia.org/wiki/Time_complexity) |
| 86 | [optimality gap](https://en.wikipedia.org/wiki/Integer_programming) | [bounded degree](https://ja.wikipedia.org/wiki/次数_%28グラフ理論%29) |
| 87 | [composite optimization](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ProximalGradientMethod.html) | [completion time](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/SchedulingProblem.html) |
| 88 | [finite time](https://en.wikipedia.org/wiki/Optimal_control#Finite_time) | [edge insertion](https://en.wikipedia.org/wiki/Dynamic_problem_%28algorithms%29#Graphs) |
| 89 | [time varying](https://en.wikipedia.org/wiki/Time-variant_system) | [information theoretic](https://ja.wikipedia.org/wiki/情報理論) |
| 90 | [gradient based](https://ja.wikipedia.org/wiki/最急降下法) | [black box](https://ja.wikipedia.org/wiki/ブラックボックス) |
| 91 | [lipschitz continuity](https://ja.wikipedia.org/wiki/リプシッツ連続) | [fixed number](https://en.wikipedia.org/wiki/Parameterized_complexity) |
| 92 | [lower level](https://en.wikipedia.org/wiki/Bilevel_optimization) | [minimum spanning](https://ja.wikipedia.org/wiki/全域木#最小全域木) |
| 93 | [closed loop](https://ja.wikipedia.org/wiki/閉ループ制御) | [total weight](https://en.wikipedia.org/wiki/Maximum_weight_matching) |
| 94 | [condition number](https://ja.wikipedia.org/wiki/条件数) | [additive error](https://en.wikipedia.org/wiki/Approximation_algorithm) |
| 95 | [forward backward](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ProximalGradientMethod.html) | [machine learning](https://ja.wikipedia.org/wiki/機械学習) |
| 96 | [proximal gradient](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/ProximalGradientMethod.html) | [minimum weight](https://ja.wikipedia.org/wiki/全域木#最小全域木) |
| 97 | [solution set](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/OptimalSolution.html) | [np hardness](https://www.msi.co.jp/solution/nuopt/docs/glossary/articles/NP-hardness.html) |
| 98 | [critical point](https://ja.wikipedia.org/wiki/臨界点_%28数学%29) | [time hypothesis](https://ja.wikipedia.org/wiki/指数時間仮説) |
| 99 | [proximal point](https://en.wikipedia.org/wiki/Proximal_operator) | [nearest neighbor](https://ja.wikipedia.org/wiki/最近傍探索) |
| 100 | [state space](https://ja.wikipedia.org/wiki/状態空間_%28制御理論%29) | [positive integer](https://ja.wikipedia.org/wiki/自然数) |

<!-- top100-table:end -->

## 用語解説

ここでは、前節で紹介した頻出用語について、それぞれの意味と関連する文献を説明します。

### lower bound

まず、math.OC 2位、cs.DS 1位の`lower bound`について。lower boundが持つ意味は非常に様々ですが、ここでは「計算量に関するlower bound」の意味だけざっくり紹介させて頂きます。

#### 計算量に関するlower bound

普通の研究では、まず何かしらの問題があって、「この問題はどれだけ速く解けるのか?」ということを考え、新しいアルゴリズムの提案をします。

例えば、離散最適化における例として、行列積計算を考えてみます。行列を知らなければ、パソコン上でよくやる掛け算をどれだけ高速に解けるか知りたい、というお話と思って下さい。

この時、そのアルゴリズムを走らせるのに必要な、理論的な計算回数にまつわる指標として $\omega$ というのを考えます。(厳密には、[こちら](https://en.wikipedia.org/wiki/Computational_complexity_of_matrix_multiplication)を参照)

素朴には $\omega \leq 3$、改良したアルゴリズムによって、[1969年](https://doi.org/10.1007/BF02165411)には $\omega \leq 2.8074$、[2024年](https://arxiv.org/abs/2404.16349v1)には $\omega < 2.371339$、2026年には未査読ながら $\omega \leq 2.25$ と激しく研究の更新が行われてきました。段々と理論的には速くなっていきます。

これらのアルゴリズムなどは、その問題を解くのに必要な計算量に対して、一つの「上限」「上界」を具体的に与えていることになり、これがmath.OC 10位、cs.DS 6位の`upper bound`にあたります。

そうすると、ここで気になってくるのは、ではどこまで速くなるの? という疑問です。

「アルゴリズムはどれだけ速く問題を解けるのか?」という問いに対して、「どんなアルゴリズムでも、この問題に対しては、これ以上速く解くことは決してできない」という、計算量の「下限」「下界」を示すのが、まさに今回論文件数で1位になった`lower bound`です。

実際、2026年において $\omega \geq 2.25$ とlower boundが未査読ながら(とはいえ正しいと信じるに足るだけの根拠を持ちつつ)示され、$\omega=2.25$ が最適な値であることが分かり、この論争に一応の終止符が打たれた、という出来事が起こりました。

連続最適化の方でも、少し事情が異なりますが、やりたいことは似ています。連続最適化のlower boundでは、ある種の難しい問題(hard instanceと呼ばれます)を適当に作り、その問題が、どんなアルゴリズムを用いても速くは解けない、ということを証明します。

#### なぜlower boundが1位なのか?

ところで、このlower boundが、なぜ論文件数で1位になったのでしょうか。理由の一つは、lower boundというのが幅広い言葉で、単に計算量のlower boundだけでなく、様々な他の指標に関してもlower boundが存在するので、言及数がさらに増えている、というのが、妥当な解釈でしょうか。

また、単にそれ自体が研究対象なだけでなく、例えば自分が何か新しいアルゴリズムを提案した時に、「このアルゴリズムはlower boundに一致しているから、最も速いアルゴリズムだと言えます」みたいな主張が出来る訳なので、要旨においても言及が増えているものと考えられます。cs.DSの47位にある`matching lower (bound)`も、まさにそのような言及です。

#### lower bound自体の研究

無論、lower boundそのものに関する研究も多数行われています。このlower boundの議論は、近年になって急に生まれたわけでもなく、1983年の[Nemirovsky, A. S., & Yudin, D. B. (1983). Problem Complexity and Method Efficiency in Optimization. John Wiley & Sons.](https://www2.isye.gatech.edu/~nemirovs/Nemirovskii_Yudin_1983.pdf)などから続く、古典的な研究テーマの一つです。

実は私は、連続最適化のlower boundの研究を最近しているのですが、lower bound、本当にめちゃくちゃ面白いんですよね。というのも、lower boundがやりたいことは、本質的には最適化アルゴリズムの最適性の証明だからです。最適化が大好きな人間にとって、最適化アルゴリズムの最適性なんて、面白いに決まっていますでしょう? 実際めちゃくちゃ楽しいです。

特に、私の研究の証明においては、「そもそも問題とは何か」「そもそもアルゴリズムとは何か」「そもそも最適化とはどういう操作を指すか」ということを非常にシビアに問われますし、最適化の本質に触れている感じもしてめちゃくちゃ面白いです。

そんな私の論文ですが、12/19にarXivにアップロードしました。この12/18用のアドベントカレンダーが一日遅れだったのはそういった事情です、すみません……。arXivにて公開されたら、こちらにリンクを貼らせてください。

### 重要な用語

続いて、その他のTOP100に関して、重要な用語をいくつかピックアップして記述します。math.OC、cs.DSの順に並べています。気になったものは展開して読んでみて下さい。

<!-- Appendixの同期: uv run --offline --no-sync --no-python-downloads python 20261299_arXivTrend2026/script/sync_optimization_words.py -->
<!-- sourceコメントは「フォルダー | 関連する集計語句」を指定する。複数語句はセミコロンで区切る。順位・件数はtop100.csvから取得し、begin/end間を自動生成する。 -->
<!-- optimization-words:source AugmentedLagrangianMethod | augmented lagrangian -->
<!-- optimization-words:source BilevelOptimization | bilevel optimization; lower level -->
<!-- optimization-words:source CompetitiveRatio | competitive ratio -->
<!-- optimization-words:source CompositeOptimization | composite optimization -->
<!-- optimization-words:source DifferentialPrivacy | differential privacy -->
<!-- optimization-words:source ExponentialTimeHypothesis | exponential time; time hypothesis -->
<!-- optimization-words:source FineGrainedComplexity | fine grained -->
<!-- optimization-words:source FixedParameterTractability | fixed parameter; parameter tractable; parameterized complexity; fpt algorithm -->
<!-- optimization-words:source FixedPoint | fixed point -->
<!-- optimization-words:source HilbertSpace | hilbert space -->
<!-- optimization-words:source ŁojasiewiczInequality | error bound -->
<!-- optimization-words:source MarkovDecisionProcess | markov decision; decision process -->
<!-- optimization-words:source MixedIntegerProgramming | mixed integer -->
<!-- optimization-words:source NashEquilibriumProblem | nash equilibrium -->
<!-- optimization-words:source OptimalTransport | optimal transport -->
<!-- optimization-words:extra WassersteinDRO | OptimalTransport -->
<!-- optimization-words:source ProximalGradient | proximal gradient; forward backward -->
<!-- optimization-words:source ProximalPointAlgorithm | proximal point -->
<!-- optimization-words:source PTAS | approximation scheme -->
<!-- optimization-words:source SaddlePointProblem | saddle point -->
<!-- optimization-words:source StreamingAlgorithm | streaming algorithm -->
<!-- optimization-words:source SubmodularFunction | submodular function -->
<!-- optimization-words:source VariationalInequality | variational inequality -->

<!-- optimization-words:begin -->

#### Mixed Integer Programming

math.OC第3位の `mixed integer` (292件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Integer_programming

解説:

混合整数計画。変数の一部に整数値を取るという制約を課し、残りの変数には連続値を許す最適化問題。非線形な目的関数を扱う場合もある。
目的関数と制約がともに線形なら、混合整数線形計画 (mixed integer linear programming, MILP) と呼ぶ。
代表的な解法には、整数条件を連続緩和した問題の解を用いて、効率的に整数値に関する場合分けを行う分枝限定法などがある。

</details>

#### Łojasiewicz Inequality

math.OC第28位の `error bound` (132件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality

![ŁojasiewiczInequality_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/%C5%81ojasiewiczInequality/Wiki.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/%C5%81ojasiewicz_inequality>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

一見するとかなり別々の条件を同じ名前で呼んでいるように見える。
前者は零点集合からの距離と関数値の関係であり、後者は関数値と勾配の関係となっている。
式の形をざっくりと見れば、不等号、絶対値、べき乗、定数などと要素は似ているが、仮定や指数の置き方などに複数の流儀があることには注意が必要。

なお、[Stanisław Łojasiewicz](https://en.wikipedia.org/wiki/Stanis%C5%82aw_%C5%81ojasiewicz)はポーランド人で、Łは[ポーランド語で使われる文字](https://ja.wikipedia.org/wiki/%C5%81)である。

[PL不等式](https://qiita.com/hari64/items/7c9e56817b0e1bcf45c7#polyak-inequality)も参照のこと。

</details>

#### Fixed Point

math.OC第29位の `fixed point` (129件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Optimal Transport

math.OC第34位の `optimal transport` (118件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Transportation_theory_(mathematics)

https://www.kspub.co.jp/book/detail/5305140.html

(佐藤竜馬さんの『最適輸送の理論とアルゴリズム』、講談社、2023年、機械学習プロフェッショナルシリーズ)
<br>

https://speakerdeck.com/joisino/ji-jie-xue-xi-nimou-bu-ta-miip-mutameno-zui-shi-shu-song-noli-lun-toarugorizumu

(佐藤竜馬さんのスライド)

解説:

最適輸送。一方の分布を他方へ移すときの輸送費用を最小化する。上記のスライドなどが非常に詳しい。

分布ロバスト最適化(DRO)やMean-field optimizationなどで、最適化との関わりが深い応用がある。

WassersteinDROの節などを参照のこと。

</details>

#### Wasserstein DRO

math.OC第34位の `optimal transport` (118件)に関連して。

<details>
<summary>文献と解説</summary>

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

</details>

#### Variational Inequality

math.OC第46位の `variational inequality` (102件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Nash Equilibrium Problem

math.OC第66位の `nash equilibrium` (89件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1

![NashEquilibriumProblem_Wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/NashEquilibriumProblem/Wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%8A%E3%83%83%E3%82%B7%E3%83%A5%E5%9D%87%E8%A1%A1>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=237

(Section 5.2.5: Mixed strategies for matrix gamesあたりなどがやや関連している)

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

</details>

#### Hilbert Space

math.OC第69位の `hilbert space` (87件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Augmented Lagrangian Method

math.OC第72位の `augmented lagrangian` (84件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Augmented_Lagrangian_method

![AugmentedLagrangianMethod_Wiki-1](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AugmentedLagrangianMethod/Wiki-1.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Augmented_Lagrangian_method>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

![AugmentedLagrangianMethod_Wiki-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/AugmentedLagrangianMethod/Wiki-2.png)

出典: [Wikipedia contributors](<https://en.wikipedia.org/wiki/Augmented_Lagrangian_method>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

解説:

拡張ラグランジュ関数法とも。ADMMはこの亜種。

</details>

#### Saddle-Point Problem

math.OC第74位の `saddle point` (82件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Saddle_point

https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf

(Boyd, S. and Vandenberghe, L., Convex Optimization, Cambridge University Press, 2004.)

![SaddlePointProblem_Convex-Optimization](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SaddlePointProblem/Convex-Optimization.png)

解説:

日本語では鞍点問題。鞍点とは要するに以下のような点のこと。

![SaddlePointProblem_Saddle-Point](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/SaddlePointProblem/Saddle-Point.png)

上記教科書の定義を満たす鞍点が存在するとき、

$$
\sup_{z\in Z}\inf_{w\in W}f(w,z)=\inf_{w\in W}\sup_{z\in Z}f(w,z)
$$

が成立しており、いかにもmin-max問題っぽい雰囲気を感じられる。
そして、zero-sum gameのような設定を考えると、互いに相手の戦略に対して最適戦略を選択した結果が鞍点になり、Nash均衡などとの結びつきも理解できる。

</details>

#### Markov Decision Process

math.OC第77位の `decision process` (79件)、math.OC第79位の `markov decision` (79件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AB%E3%82%B3%E3%83%95%E6%B1%BA%E5%AE%9A%E9%81%8E%E7%A8%8B

![MarkovDecisionProcess_wiki](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/MarkovDecisionProcess/wiki.png)

出典: [Wikipedia contributors](<https://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AB%E3%82%B3%E3%83%95%E6%B1%BA%E5%AE%9A%E9%81%8E%E7%A8%8B>), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 画像: [Markov Decision Process.svg](<https://commons.wikimedia.org/wiki/File:Markov_Decision_Process.svg>) / waldoalvarez / [CC BY-SA 4.0](<https://creativecommons.org/licenses/by-sa/4.0/>)。

解説:

Markov Processの拡張。行動と報酬が追加されている。
いくつか定義があるようだが、Wikiでは以下の4つ組で定義されている:

- 状態空間S (システムや環境が取り得る状態の全体)
- 行動空間A (通常の状態遷移ではない。行動 $a \in A$ を取ると、次にどの状態へ遷移するか、という確率が変化する。行動と遷移は100%結びついている訳ではない)
- 遷移関数T (状態 $s_t$ で行動 $a_t$ を取った時に状態 $s_{t+1}$ に遷移するのは何%か? を定める)
- 報酬関数R (いくつか定義があるようだが、状態 $s_t$ で行動 $a_t$ を取った時の期待利得がいくらか。報酬は遷移先ごとに定まる定義もある)

基本的には動的計画法で解くが、線形計画法や混合整数線形計画法で解くこともあるらしく、こちらはより複雑な設定への対処や数学的な理解などが主目的のようである。

</details>

#### Bilevel Optimization

math.OC第83位の `bilevel optimization` (76件)、math.OC第92位の `lower level` (70件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Composite Optimization

math.OC第87位の `composite optimization` (74件)に関連する。

<details>
<summary>文献と解説</summary>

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

[Fully composite optimization](https://qiita.com/hari64/items/7c9e56817b0e1bcf45c7#fully-composite)の節も参照のこと。

</details>

#### Proximal Gradient

math.OC第95位の `forward backward` (68件)、math.OC第96位の `proximal gradient` (68件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Proximal Point Algorithm

math.OC第99位の `proximal point` (67件)に関連する。

<details>
<summary>文献と解説</summary>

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

としていたので、それと比べると分かりやすい。近接勾配法で滑らかな項を0にした場合にあたる。

</details>

#### Competitive Ratio

cs.DS第9位の `competitive ratio` (175件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Fixed-Parameter Tractability

cs.DS第20位の `fixed parameter` (113件)、cs.DS第40位の `parameter tractable` (71件)、cs.DS第55位の `parameterized complexity` (56件)、cs.DS第72位の `fpt algorithm` (45件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Parameterized_complexity

解説:

具体例として、頂点被覆問題を考える。頂点数 $n$ の無向グラフに対し、高々 $k$ 個の頂点を選び、すべての辺の少なくとも一方の端点を選択できるかを判定したい。

この問題はNP完全であり、素朴な全探索では $\binom{n}{k}$ 通りの候補を調べる必要がある。青が選択した $k$ 頂点、オレンジが被覆されていない辺、緑が正解を表す。

![FixedParameterTractability_vertex_cover_exhaustive](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedParameterTractability/vertex_cover_exhaustive.png)

しかし、$k$ が十分小さい場合は効率的に解ける。未被覆の辺に着目すると、その両端の少なくとも一方は必ず選ぶ必要があるので場合分け出来る。下図では黒く太く描画した辺で場合分けをしている。探索木の深さは高々 $k$ なので、計算量は高々 $\mathcal{O}(2^k n^2)$ となる。

![FixedParameterTractability_vertex_cover_branching](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/FixedParameterTractability/vertex_cover_branching.png)

この例から、単に問題の入力サイズ $n$ だけに着目すると難しいが、その問題が持つパラメータ $k$ が十分小さい固定値だと、効率的に解ける、特に、$n$ の指数が $k$ に依存しないことがあると分かる。
このようなパラメータに着目する計算量理論をParameterized Complexityと呼ぶ。

特に、[計算可能関数](https://ja.wikipedia.org/wiki/%E8%A8%88%E7%AE%97%E5%8F%AF%E8%83%BD%E9%96%A2%E6%95%B0) $f$ を用いて、$f(k) n^{\mathcal{O}(1)}$ 時間で解けるならFixed Parameter Tractableといい、このようなパラメータ化問題のクラスをFPTと呼ぶ。

</details>

#### PTAS

cs.DS第27位の `approximation scheme` (86件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Polynomial-time_approximation_scheme

https://dl.acm.org/doi/10.1145/290179.290180

(Arora, S., Polynomial Time Approximation Schemes for Euclidean Traveling Salesman and Other Geometric Problems, Journal of the ACM, 45(5):753–782, 1998.)

![PTAS_Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems.png)

![PTAS_Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/PTAS/Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2.png)

解説:

多項式時間近似スキーム(Polynomial-Time Approximation Scheme)。近似アルゴリズムの一種。

Wikiの説明の通りで、任意の $\epsilon > 0$ に対して、近似比 $1 + \epsilon$ の近似解を多項式時間で求めるアルゴリズムが存在することをいう。

ただし、PTASは、問題の大きさ $n$ の多項式時間であることが必須だが、その指数に $\epsilon$ が含まれてもよい。なので、$\mathcal{O}(n^{1/\epsilon})$ などでも許される。

1998年と大分古典的な結果だが、固定次元のユークリッド距離における巡回セールスマン問題は、PTASを持つ。上の引用では、空間を四分木のように分割し、各境界を横切る回数と位置を制限することで、動的計画法で扱う状態数を抑えている。近似誤差と次元を固定すれば、この状態数を抑えた探索が入力サイズの多項式時間で行える。

</details>

#### Exponential Time Hypothesis

cs.DS第49位の `exponential time` (62件)、cs.DS第98位の `time hypothesis` (36件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Streaming Algorithm

cs.DS第56位の `streaming algorithm` (55件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Streaming_algorithm

https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm

解説:

ストリーミングアルゴリズム。
順に到着する大量のデータを、全体を保存せず、限られた記憶量で処理する。
通常は一回、あるいは少数回の走査で、最後に必要な統計量などを出力する。

例えば平均値を求める場合、総和と件数だけを保持すればよい。
競プロ文脈だと、[Boyer–Moore majority vote algorithm](https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm)が有名かも(主観)。

</details>

#### Fine-Grained Complexity

cs.DS第65位の `fine grained` (48件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Submodular Function

cs.DS第67位の `submodular function` (48件)に関連する。

<details>
<summary>文献と解説</summary>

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

</details>

#### Differential Privacy

cs.DS第77位の `differential privacy` (41件)に関連する。

<details>
<summary>文献と解説</summary>

文献:

https://en.wikipedia.org/wiki/Differential_privacy

https://en.wikipedia.org/wiki/Local_differential_privacy

https://en.wikipedia.org/wiki/Randomized_response

https://arxiv.org/abs/0903.4510

https://www.cs.ucdavis.edu/~franklin/ecs289/2010/dwork_2008.pdf

(Dwork, C., Differential Privacy: A Survey of Results, TAMC 2008, LNCS 4978:1–19.)

![DifferentialPrivacy_Differential-Privacy-A-Survey-of-Results](https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/20260827_OptimizationWords/DifferentialPrivacy/Differential-Privacy-A-Survey-of-Results.png)

解説:

Differential Privacyというのがあり、これはデータのプライバシーを守りながら統計的処理を行うフレームワークのこと。

Randomized Response (確率的応答法)が代表例。
正直には答えにくいアンケートを行う。
回答者は質問者に見えないところで、公平なコインを投げる。
表なら、正直に答える。裏なら、もう一度公平なコインを投げ、その表裏でYes/Noを選ぶ。

局所差分プライバシーの定義では、任意の真の回答 $x,x'$ と観測される回答 $y$ に対して、

$$
\Pr[M(x)=y]\leq e^\varepsilon\Pr[M(x')=y]
$$

が成立することを要求する。ここで、$M$ は上記のようなアルゴリズムを指す。

例えば、Yes が観測される確率は、真の回答が Yes の場合は $3/4$、No の場合は $1/4$ である。No が観測される場合も同様。
よって、真の回答の違いによる同一の回答の出力確率の比は最大で $3$ となる。
したがって、上記の不等式を満たす最小の $\varepsilon$ は $e^\varepsilon=3$ より $\varepsilon=\log 3$ なので、この方法は $\varepsilon=\log 3$ の局所差分プライバシーを満たす。

これらに基づいた話を、最適化で行う。データに紐づくプライバシーを守りながら、最適化を行う。

</details>

<!-- optimization-words:end -->

### その他の用語について

上記にあげた用語毎の解説は[最適化関連の個人的用語集](https://qiita.com/hari64/items/7c9e56817b0e1bcf45c7)という私が書いている別記事にも記載しています。8割方は今回新たに書き起こし、残り2割ほどは元々書いていたものです。こちらも今年は力を入れて書いていたので、もし興味があれば。

https://qiita.com/hari64/items/7c9e56817b0e1bcf45c7

## 議論

最後に、少しだけ生成AIに関する議論をします。AIが云々という話は個人的にあまり好きでないのですが。

### 生成AIの影響

まず、本記事冒頭で見せた論文数のグラフで、9月頃から論文数が急増していたかと思います。そして、これは理論研究におけるブレイクスルーとも呼ぶ人が多い、ChatGPT 5.6 Solがリリースされた6月から3ヶ月後頃にあたります。また、少なくとも連続最適化において、とある研究チームが生成AIの出力をほぼそのまま論文として大量にarXivへ投稿し、その新規性や論文の扱いについて議論になりましたし、lower boundは一種の反例を作るという性質上、生成AIと親和性が高いです。

今回の記事ではlower boundが1位となっていますが、これがそのまま今の研究者の関心の高さを示しているとは全く思いません。生成AI製なのが色濃く出すぎだろ、という論文もいくつかあります。

一方で、lower boundが分野にとっても重要で、かつ面白いというのは私にとってゆるぎない事実ですし、たとえ今日における生成AIの進展がなくても、私は変わらずlower boundの研究に興味を持っていたことは間違いないと思います。それ故に、ちょっと今の状況は微妙に思う気持ちも実はあります……。lower boundの研究が健全に発展してほしいと強く願います。

### 理論研究者の端くれとして

そして、せっかく非研究者の方が多く読まれるであろう記事なので、少しだけ持論などを。

別に私自身が言われた訳では全くないですが「最近はAIで何でも解けるんでしょ? 理論研究者なんて無価値じゃん」みたいに言われたと考えると、「まあ、そうかも知れないですね……」と特に最近は若干なります。lower boundというAIとの親和性が高いテーマを研究していることも背景ですが、しかしリーマン予想も解ける時代です。

周りの博士課程の学生にも諦めの雰囲気を感じる人はいますし、何より個人的には罪悪感を覚えるなぁというタイミングが多々あります。私は現在博士課程1年目ですが、日本学術振興会の特別研究員として、月に22万円ほどの支援を受けています。そしてこれは、この記事の読者の過半数であろう非研究者の方々の税金です。なので、あくまで個人の感想ですが、「いやー、それだけのお金に見合うだけの価値を研究で生み出せているのだろうか……」とも思います。(この辺は色々な考え方があるので、あくまで個人の感想ですということを繰り返し強調しておきます)

今はまだ、自分が深く考え、細部まで納得し、言葉に落とし、数式を書き換え、共著者の先生方と議論する過程において、なにかしらの付加価値が生まれていると信じたいですが、この先どうなるかは分かりません。もはや人類の限界と言えばそうかも知れませんが、AIの後塵を拝するだけの研究に、価値は生まれるのでしょうか。

ただ、そこで諦めたら、それこそ本当に何の価値も生まれなくなってしまうので、この先も自分の頭で出来るだけ多くの事を考えていたいと思いますし、今も、これからも、何かしらの価値を返せるだけの研究と活動をしていたいと思っています。

非研究者の皆様方には、本当にいつもありがとうございますという謝意と、これからも精進してまいりますという決意を伝えて、本記事を結ぼうかと思います。

以上です。ありがとうございました。
