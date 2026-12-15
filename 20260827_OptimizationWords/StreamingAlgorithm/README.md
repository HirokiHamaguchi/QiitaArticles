# Streaming Algorithm

文献:

https://en.wikipedia.org/wiki/Streaming_algorithm

https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm

解説:

ストリーミングアルゴリズム。
順に到着する大量のデータを、全体を保存せず、限られた記憶量で処理する。
通常は一回、あるいは少数回の走査で、最後に必要な統計量などを出力する。

例えば平均値を求める場合、総和と件数だけを保持すればよい。
競プロ文脈だと、[Boyer–Moore majority vote algorithm](https://en.wikipedia.org/wiki/Boyer%E2%80%93Moore_majority_vote_algorithm)が有名かも(主観)。
