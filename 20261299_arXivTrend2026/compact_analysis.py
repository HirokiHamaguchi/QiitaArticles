"""Count-based TOP100 report from a saved snapshot; no network operations."""

from collections import Counter
from dataclasses import asdict
import csv
import hashlib
import json
from pathlib import Path
import platform

from generic_expressions import exclusion_reason, normalized_exclusions
from paper_filter import CONTROL_PHRASES, control_hits, filter_settings
from run_analysis import OUTPUT, SETTINGS, SOURCE
from snapshot_io import iter_snapshot, period_months
from term_normalization import normalized_bigrams, plural_aliases, spelling_segments


TOP = 100
MIN_DOCUMENTS = 20


def prepare_snapshot(source, settings):
    settings.validate()
    end = period_months(settings.target_year, settings.cutoff_month)[-1]
    papers, excluded = [], []
    raw, monthly = Counter(), Counter()
    seen, vocabulary = set(), set()
    for paper in iter_snapshot(source):
        month = paper.submitted.strftime("%Y-%m")
        if paper.categories[0] != "math.OC" or not f"{settings.start_year}-01" <= month <= end:
            continue
        if paper.paper_id in seen:
            raise ValueError(f"Duplicate paper: {paper.paper_id}")
        seen.add(paper.paper_id)
        raw[month] += 1
        monthly.setdefault(month, 0)
        hits = control_hits(paper.title, paper.abstract)
        if hits:
            excluded.append({"論文ID": paper.paper_id, "初回投稿月": month,
                             "一致した除外語句": "; ".join(hits), "題名": paper.title})
            continue
        papers.append(paper)
        monthly[month] += 1
        for text in (paper.title, paper.abstract):
            for segment in spelling_segments(text):
                vocabulary.update(segment)
    expected = {f"{year}-{month:02d}" for year in range(settings.start_year, settings.target_year + 1)
                for month in range(1, 13) if f"{year}-{month:02d}" <= end}
    if set(raw) != expected:
        raise ValueError("Missing months in raw snapshot")
    return papers, plural_aliases(vocabulary), raw, monthly, excluded


def rank_terms(papers, aliases, settings, top=TOP, minimum=MIN_DOCUMENTS):
    windows = [period_months(settings.target_year, settings.cutoff_month, lag) for lag in (0, 1)]
    counts, totals = [Counter(), Counter()], [0, 0]
    for paper in papers:
        month = paper.submitted.strftime("%Y-%m")
        for lag, window in enumerate(windows):
            if month in window and paper.abstract.strip():
                totals[lag] += 1
                # A set per paper merges repeated mentions and spelling variants.
                counts[lag].update(normalized_bigrams(paper.abstract, aliases))
    if top < 1 or minimum < 1 or min(totals) == 0:
        raise ValueError("Need positive limits and nonempty comparison periods")
    words, phrases = normalized_exclusions(aliases)
    candidates, audit = [], []
    for term, current in sorted(counts[0].items()):
        if current < minimum:
            continue
        reason = exclusion_reason(term, words, phrases)
        row = {"語句": term, "直近12か月件数": current, "直前12か月件数": counts[1][term],
               "件数差": current - counts[1][term]}
        audit.append({**row, "除外理由": reason})
        if not reason:
            candidates.append(row)
    ranked = sorted(candidates, key=lambda row: (-row["直近12か月件数"], row["語句"]))
    if len(ranked) < top:
        raise ValueError(f"Only {len(ranked)} candidates; cannot fill TOP{top} without changing rules")
    selected = [{"順位": i, **row} for i, row in enumerate(ranked[:top], 1)]
    selected_terms = {row["語句"] for row in selected}
    for row in audit:
        row["TOP100採用"] = "はい" if row["語句"] in selected_terms else "いいえ"
    return selected, audit, totals, windows


def write_csv(path, columns, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def write_summary(path, totals, windows, monthly, excluded_count):
    lines = ["# math.OC: 論文数と2-gram件数TOP100", "",
             "## 対象論文数", "",
             "![対象論文の月別件数](overview/corpus_volume.png)", "",
             f"2020年以降の主分類math.OCから文章条件で{excluded_count:,}件を除外し、{sum(monthly.values()):,}件を採用した。", "",
             "## 件数TOP100と前年からの件数差", "",
             "![2-gram件数TOP100](overview/selected_changes.png)", "",
             f"直近: {windows[0][0]}〜{windows[0][-1]} ({totals[0]:,}論文)。",
             f"直前: {windows[1][0]}〜{windows[1][-1]} ({totals[1]:,}論文)。", "",
             "## ランキングの作り方", "",
             "1. 主分類math.OCだけを使う。eess.SYなどの副分類による除外や、題名の採用キーワード条件は使わない。",
             "2. 題名または要旨に、以下の制御系語句が1つでもあれば論文を除外する。大文字・小文字、英字間ハイフン、末尾の複数形sを吸収する。",
             "3. 採用した論文の要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。",
             "4. 正規化後の隣接2語を抽出する。単語を削除して新しい隣接関係は作らない。同じ論文内の反復や異表記は合わせて1件と数える。",
             "5. 一般的な文章表現・定型句をgeneric_expressions.pyの編集可能なルールで除外する。",
             f"6. 直近12か月に{MIN_DOCUMENTS}論文以上で出現する語を候補に、直近の件数の降順でTOP{TOP}を採用する。同数は語句の辞書順。",
             "7. 直前12か月の同じ語の件数を数え、直近件数−直前件数を図に重ねる。増加順や減少順での選定、出現率の比較は行わない。", "",
             "除外語句:", "", ", ".join(f"`{phrase}`" for phrase in CONTROL_PHRASES), "",
             "## 図の読み方と集計上の注意", "",
             "棒の高さは直近の言及論文数、黒い横線は直前の件数。緑は増加部分、赤の斜線は直前から減った部分。",
             "各語の上に直近件数と件数差を表示する。25語ずつ横に並べ、上から順位1〜25、26〜50、51〜75、76〜100の4段。",
             "縦軸の範囲は段ごとに調整するので、段をまたぐ棒の高さは縦軸の数値で読む。", "",
             "ハイフンを空白にするため、mixed-integer programmingからはmixed integerとinteger programmingの2組が得られる。",
             "単複形は推定した単数形がコーパスに存在する場合だけ統合し、analysis・biasなどを保護する。",
             "non-convexはnonconvexとして否定を保持する。strongly convexとstrong convexityなど派生形・同義語全般は統合しない。", "",
             "本文脈ではない背景説明の制御系語句でも論文が除外され得る。除外語を書かない制御論文は残る。",
             "一般表現の除外も意味理解による完全な分類ではない。各行を独立した研究分野や研究の質の順位とは解釈しない。",
             "論文総数が増えると語句の件数も増えやすい。ここで示すのは絶対件数と件数差である。", "",
             "初回投稿月で期間を分け、取得時点の要旨を使う。版別の文章復元はしていない。",
             "取得済みXML・JSONLは変更せず、入力ハッシュと保存API応答の月別件数を照合した。独立した外部資料との収録件数照合はしていない。", ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    from plot_overview import plot_corpus_volume, plot_selected

    download = json.loads((SOURCE.parent / "download_manifest.json").read_text(encoding="utf-8"))
    with SOURCE.open("rb") as stream:
        source_hash = hashlib.file_digest(stream, "sha256").hexdigest()
    if download["status"] != "complete" or source_hash != download["snapshot_sha256"]:
        raise ValueError("Snapshot differs from the completed download")
    papers, aliases, raw, monthly, excluded = prepare_snapshot(SOURCE, SETTINGS)
    if dict(raw) != {row["month"]: row["primary_math_oc"] for row in download["monthly_audit"]}:
        raise ValueError("Raw monthly counts differ from saved API responses")
    ranked, audit, totals, windows = rank_terms(papers, aliases, SETTINGS)
    OUTPUT.mkdir(exist_ok=True)
    write_csv(OUTPUT / "top100.csv", list(ranked[0]), ranked)
    write_csv(OUTPUT / "selection_audit.csv", list(audit[0]), audit)
    write_csv(OUTPUT / "excluded_papers.csv", ["論文ID", "初回投稿月", "一致した除外語句", "題名"], excluded)
    overview = OUTPUT / "overview"
    overview.mkdir(exist_ok=True)
    family, version = plot_selected(ranked, totals, windows, overview)
    plot_corpus_volume(monthly, overview)
    write_summary(OUTPUT / "summary.md", totals, windows, monthly, len(excluded))
    files = ("compact_analysis.py", "run_analysis.py", "snapshot_io.py", "paper_filter.py",
             "text_features.py", "term_normalization.py", "generic_expressions.py", "plot_overview.py")
    manifest = {"status": "complete", "source_sha256": source_hash, "settings": asdict(SETTINGS),
                "document_filter": filter_settings(), "normalization_plural_aliases": aliases,
                "top": TOP, "minimum_current_documents": MIN_DOCUMENTS, "windows": windows,
                "comparison_documents": totals, "monthly_documents": dict(sorted(monthly.items())),
                "raw_documents": sum(raw.values()), "excluded_documents": len(excluded),
                "python": platform.python_version(), "matplotlib": version, "font": family,
                "code_sha256": {name: hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest()
                                for name in files}}
    (OUTPUT / "compact_manifest.json").write_text(json.dumps(
        manifest, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
