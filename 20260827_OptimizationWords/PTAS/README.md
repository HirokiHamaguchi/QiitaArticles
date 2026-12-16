# PTAS

文献:

https://en.wikipedia.org/wiki/Polynomial-time_approximation_scheme

https://dl.acm.org/doi/10.1145/290179.290180

![Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems](Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems.png)

![Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2](Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2.png)

解説:

多項式時間近似スキーム(Polynomial-Time Approximation Scheme)。近似アルゴリズムの一種。

Wikiの説明の通りで、任意の $\epsilon > 0$ に対して、近似比 $1 + \epsilon$ の近似解を多項式時間で求めるアルゴリズムが存在することをいう。

ただし、PTASは、問題の大きさ $n$ の多項式時間であることが必須だが、その指数に $\epsilon$ が含まれてもよい。なので、$\mathcal{O}(n^{1/\epsilon})$ などでも許される。

1998年と大分古典的な結果だが、ユークリッド距離における巡回セールスマン問題は、PTASらしい。四分木っぽい分割と動的計画法で解けるらしい、知らない結果すぎる……
