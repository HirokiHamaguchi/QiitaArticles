# Composite Optimization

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
