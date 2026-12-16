# Fixed-Parameter Tractability

文献:

https://en.wikipedia.org/wiki/Parameterized_complexity

解説:

具体例として、頂点被覆問題を考える。頂点数 $n$ の無向グラフに対し、高々 $k$ 個の頂点を選び、すべての辺の少なくとも一方の端点を選択できるかを判定したい。

この問題はNP完全であり、素朴な全探索では $\binom{n}{k}$ 通りの候補を調べる必要がある。青が選択した $k$ 頂点、オレンジが被覆されていない辺、緑が正解を表す。

![vertex_cover_exhaustive](vertex_cover_exhaustive.png)

しかし、$k$ が十分小さい場合は効率的に解ける。未被覆の辺に着目すると、その両端の少なくとも一方は必ず選ぶ必要があるので場合分け出来る。下図では黒く太く描画した辺で場合分けをしている。探索木の深さは高々 $k$ なので、計算量は高々 $\mathcal{O}(2^k n^2)$ となる。

![vertex_cover_branching](vertex_cover_branching.png)

この問題より、単に問題の入力サイズ $n$ だけに着目すると難しいが、その問題が持つパラメータ $k$ が十分小さい固定値だと、効率的に解ける、特に、$n$ の指数に $k$ が依存しないことがあると分かる。
このようなパラメータに着目する計算量理論をParameterized Complexityと呼ぶ。

特に、[計算可能関数](https://ja.wikipedia.org/wiki/%E8%A8%88%E7%AE%97%E5%8F%AF%E8%83%BD%E9%96%A2%E6%95%B0) $f$ を用いて、$f(k) n^{\mathcal{O}(1)}$ 時間で解けるならFixed Parameter Tractableといい、このようなパラメータ化問題のクラスをFPTと呼ぶ。
