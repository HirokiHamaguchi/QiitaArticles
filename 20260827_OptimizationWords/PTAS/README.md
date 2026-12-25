# PTAS

文献:

https://en.wikipedia.org/wiki/Polynomial-time_approximation_scheme

https://ja.wikipedia.org/wiki/%E5%A4%9A%E9%A0%85%E5%BC%8F%E6%99%82%E9%96%93%E8%BF%91%E4%BC%BC%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0

![Wiki](Wiki.png)

https://dl.acm.org/doi/10.1145/290179.290180

(Arora, S., Polynomial Time Approximation Schemes for Euclidean Traveling Salesman and Other Geometric Problems, Journal of the ACM, 45(5):753–782, 1998.)

![Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems](Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems.png)

![Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2](Polynomial-Time-Approximation-Schemes-for-Euclidean-Traveling-Salesman-and-Other-Geometric-Problems-2.png)

解説:

多項式時間近似スキーム(Polynomial-Time Approximation Scheme)。近似アルゴリズムの一種。

Wikiの説明の通りで、最小化問題の場合、任意の $\epsilon > 0$ に対して、近似比 $1 + \epsilon$ の近似解を多項式時間で求めるアルゴリズムが存在することをいう。

ただし、PTASは、問題の大きさ $n$ の多項式時間であることが必須だが、その指数に $\epsilon$ が含まれてもよい。なので、$\mathcal{O}(n^{1/\epsilon})$ などでも許される。

1998年と大分古典的な結果だが、固定次元のユークリッド距離における巡回セールスマン問題は、PTASを持つ。上の引用では、空間を四分木のように分割し、各境界を横切る回数と位置を制限することで、動的計画法で扱う状態数を抑えている。近似誤差と次元を固定すれば、この状態数を抑えた探索が入力サイズの多項式時間で行える。
