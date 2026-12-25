# Competitive Ratio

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
