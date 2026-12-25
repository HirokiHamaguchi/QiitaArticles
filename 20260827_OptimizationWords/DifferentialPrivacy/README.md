# Differential Privacy

文献:

https://en.wikipedia.org/wiki/Differential_privacy

https://en.wikipedia.org/wiki/Local_differential_privacy

https://en.wikipedia.org/wiki/Randomized_response

https://arxiv.org/abs/0903.4510

(Gupta, A., Ligett, K., McSherry, F., Roth, A. and Talwar, K., Differentially Private Combinatorial Optimization, arXiv:0903.4510, 2009.)
<br>

https://www.cs.ucdavis.edu/~franklin/ecs289/2010/dwork_2008.pdf

(Dwork, C., Differential Privacy: A Survey of Results, TAMC, LNCS 4978:1–19, 2008.)

![Differential-Privacy-A-Survey-of-Results](Differential-Privacy-A-Survey-of-Results.png)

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
