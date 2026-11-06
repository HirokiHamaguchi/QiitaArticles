# Euclidean Bottleneck Steiner Tree Problem

文献:

https://arxiv.org/abs/2611.05733

(下画像の出典)

![Mixed-Integer-Second-Order-Cone-Formulations-for-the-Euclidean-Bottleneck-Steiner-Tree-Problem-in-R-d](Mixed-Integer-Second-Order-Cone-Formulations-for-the-Euclidean-Bottleneck-Steiner-Tree-Problem-in-R-d.png)

解説:

頭文字を取ってEBSTPとも。通常のSteiner Tree Problemが辺長の合計の最小化をするのに対し、こちらはbottleneck、つまり、最大の辺長の最小化をしている。違いは上図を見ると分かりやすい。

端点以外に高々 $k$ 個の節点しか追加できないという制約がつく。もし無限に節点を追加できるのなら、答えは0になるからである。
