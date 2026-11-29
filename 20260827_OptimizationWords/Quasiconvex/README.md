# Quasiconvex

文献:

https://en.wikipedia.org/wiki/Quasiconvex_function

![Wiki](Wiki.png)

解説:

[準凸関数](https://ja.wikipedia.org/wiki/%E6%BA%96%E5%87%B8%E9%96%A2%E6%95%B0)とも。任意の劣位集合が凸関数であること。

同値な定義として、任意の $x, y \in S$ および $\lambda \in [0, 1]$ に対して、

$$
f(\lambda x + (1 - \lambda) y) \leq \max(f(x), f(y))
$$

が成り立つこと。

先のWiki画像で言えば、右上の $\sqrt{\lvert x \rvert}$ みたいなグラフは準凸関数であるが、右下の4次関数みたいなグラフは、谷底同士の2点を結ぶと、中央の山が上に出てくるので、準凸関数ではない。

狭義準凸関数(strictly quasiconvex function)は、$\leq$ の代わりに $<$ を使う。
