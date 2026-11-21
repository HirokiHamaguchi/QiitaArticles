# math.OC: 論文数と2-gram件数TOP100

## 対象論文数

![対象論文の月別件数](overview/corpus_volume.png)

2020年以降の主分類math.OCを19,783件採用した。制御系語句による除外は6,202件。

## 件数TOP100と前年からの件数差

![2-gram件数TOP100](overview/selected_changes.png)

直近: 2025-11〜2026-10 (4,152論文)。
直前: 2024-11〜2025-10 (3,196論文)。

## ランキングの作り方

1. 主分類math.OCだけを使う。副分類による追加除外は行わない。
2. 題名または要旨に、以下の制御系語句が1つでもあれば論文を除外する。大文字・小文字、英字間ハイフン、末尾の複数形sを吸収する。
3. 採用した論文の要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。
4. 正規化後の隣接2語を抽出する。単語を削除して新しい隣接関係は作らない。同じ論文内の反復や異表記は合わせて1件と数える。
5. 一般的な文章表現・定型句をanalysis_config.pyの編集可能なルールで除外する。
6. 直近12か月に20論文以上で出現する語を候補に、直近の件数の降順でTOP100を採用する。同数は語句の辞書順。
7. 直前12か月の同じ語の件数を数え、直近件数−直前件数を図に重ねる。増加順や減少順での選定、出現率の比較は行わない。

除外語句:

`optimal control`, `stochastic control`, `feedback control`, `model predictive control`, `control system`, `control theory`, `controller`, `controllability`, `observability`, `stabilization`, `stabilisation`, `hamilton jacobi bellman`, `hjb`, `linear quadratic regulator`

## 図の読み方と集計上の注意

棒の高さは直近の言及論文数、黒い横線は直前の件数。緑は増加部分、赤の斜線は直前から減った部分。
各語の上に直近件数と件数差を表示する。25語ずつ横に並べ、上から順位1〜25、26〜50、51〜75、76〜100の4段。
全段で1件あたりの縦幅と50件刻みの目盛を揃える。表示上限に比例して段の高さを変え、同じ件数は段をまたいでも同じ高さで示す。

ハイフンを空白にするため、mixed-integer programmingからはmixed integerとinteger programmingの2組が得られる。
単複形は推定した単数形がコーパスに存在する場合だけ統合し、analysis・biasなどを保護する。
non-convexはnonconvexとして否定を保持する。strongly convexとstrong convexityなど派生形・同義語全般は統合しない。

本文脈ではない背景説明の制御系語句でも論文が除外され得る。除外語を書かない制御論文は残る。
一般表現の除外も意味理解による完全な分類ではない。各行を独立した研究分野や研究の質の順位とは解釈しない。
open question・prior workなどの文章表現やtime algorithm・algorithm achieveなどの不完全な語句を両分類共通で除外する。lower bound・polynomial time・running timeなどの技術用語は残す。
論文総数が増えると語句の件数も増えやすい。ここで示すのは絶対件数と件数差である。

初回投稿月で期間を分け、取得時点の要旨を使う。版別の文章復元はしていない。
取得済みXML・JSONLは変更せず、入力ハッシュと保存API応答の月別件数を照合した。独立した外部資料との収録件数照合はしていない。
