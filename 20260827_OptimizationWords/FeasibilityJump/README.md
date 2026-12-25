# Feasibility Jump

文献:

https://link.springer.com/article/10.1007/s12532-023-00234-8

(Luteberget, B. and Sartor, G., Feasibility Jump: An LP-Free Lagrangian MIP Heuristic, Mathematical Programming Computation, 2023.)

解説:

上記提案論文のAbstractからの要約:

Feasibility Jump(FJ)は、混合整数線形計画問題 (MIP) の実行可能解を高速に見つけるためのヒューリスティック。

実行可能解が存在しても必ず発見できるとは限らず、得られた解の最適性は一般に保証されず、実行不可能性も判定できないが、LPを使わないMIPヒューリスティックを競うMIP 2022 Computational CompetitionでFJに基づく解法が1位を獲得した。

任意の変数への値の割り当てから出発し、変数を1つ選んで、制約違反に関する重み付き和を最小にする値へ更新する操作を繰り返す。この重みはラグランジュ乗数に対応する。いくつかの問題では重くなりがちな、連続緩和問題の解を必要としないのも特徴。
