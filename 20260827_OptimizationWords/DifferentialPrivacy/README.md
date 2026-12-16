# Differentially Private Combinatorial Optimization

文献:

https://en.wikipedia.org/wiki/Differential_privacy

https://en.wikipedia.org/wiki/Local_differential_privacy

https://en.wikipedia.org/wiki/Randomized_response

https://arxiv.org/abs/0903.4510

https://www.cs.ucdavis.edu/~franklin/ecs289/2010/dwork_2008.pdf

![Differential-Privacy-A-Survey-of-Results](Differential-Privacy-A-Survey-of-Results.png)

解説:

Differential Privacyというのがあり、これはデータのプライバシーを守りながら統計的処理を行うフレームワークのこと。

まずはそれを説明する。Randomized Response (確率的応答法)が代表例。

正直には答えにくいアンケートを行う。
回答者は質問者に見えないところで、公平なコインを投げる。
裏なら、常にYesと答える。
表なら、正直に答える。
Yesと答えられても、質問者は裏だったのか本当にYesだったのか分からず、プライバシーが守られる。

これに似たような話を、最適化で行う。データに紐づくプライバシーを守りながら、最適化を行う。
離散最適化の方で主に発展しているようである。
