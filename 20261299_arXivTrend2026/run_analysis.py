"""Read a saved snapshot and generate the offline TOP100 report."""

from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date, timezone
from email.utils import parsedate_to_datetime
import csv
import gzip
import hashlib
import json
from pathlib import Path

from analysis_config import (
    CATEGORIES, CONTROL_CATEGORIES, CONTROL_PHRASES, CUTOFF_MONTH, DATA_DIRS,
    END_MONTH, MIN_DOCUMENTS, RESULT_DIRS, START_YEAR, TARGET_YEAR, TOP,
)
from text_processing import (
    control_hits, exclusion_reason, normalized_bigrams, normalized_exclusions,
    plural_aliases, spelling_segments,
)


def period_months(year, month, lag=0):
    end = year * 12 + month - 1 - 12 * lag
    return [f"{index // 12:04d}-{index % 12 + 1:02d}" for index in range(end - 11, end + 1)]


@dataclass(frozen=True)
class Paper:
    paper_id: str
    submitted: date
    title: str
    abstract: str
    categories: tuple[str, ...]


def parse_paper(record):
    # v1 is the initial submission date, not the text version being analyzed.
    versions = [v for v in record["versions"] if v["version"] == "v1"]
    if len(versions) != 1:
        raise ValueError("Exactly one v1 version is required")
    submitted = parsedate_to_datetime(versions[0]["created"])
    if submitted.tzinfo is None:
        raise ValueError("Submission time must contain a timezone")
    paper_id, title, abstract = record["id"], record["title"], record["abstract"]
    if not isinstance(paper_id, str) or not paper_id.strip():
        raise ValueError("Missing paper id")
    if not isinstance(title, str) or not isinstance(abstract, str):
        raise ValueError("title and abstract must be strings")
    categories = tuple(record["categories"].split())
    if not categories:
        raise ValueError("Missing categories")
    return Paper(paper_id, submitted.astimezone(timezone.utc).date(), title, abstract, categories)


def iter_snapshot(path: Path) -> Iterator[Paper]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            try:
                yield parse_paper(json.loads(line))
            except (KeyError, TypeError, ValueError, IndexError) as error:
                raise ValueError(f"{path.name}:{number}: {error}") from error


def prepare_snapshot(source, category):
    end = period_months(TARGET_YEAR, CUTOFF_MONTH)[-1]
    papers, excluded = [], []
    raw, monthly = Counter(), Counter()
    seen, vocabulary = set(), set()
    for paper in iter_snapshot(source):
        month = paper.submitted.strftime("%Y-%m")
        if paper.categories[0] != category or not f"{START_YEAR}-01" <= month <= end:
            continue
        if paper.paper_id in seen:
            raise ValueError(f"Duplicate paper: {paper.paper_id}")
        seen.add(paper.paper_id)
        raw[month] += 1
        monthly.setdefault(month, 0)
        hits = control_hits(paper.title, paper.abstract) if category in CONTROL_CATEGORIES else []
        if hits:
            excluded.append({"論文ID": paper.paper_id, "初回投稿月": month,
                             "一致した除外語句": "; ".join(hits), "題名": paper.title})
            continue
        papers.append(paper)
        monthly[month] += 1
        for text in (paper.title, paper.abstract):
            for segment in spelling_segments(text):
                vocabulary.update(segment)
    expected = {f"{year}-{month:02d}" for year in range(START_YEAR, TARGET_YEAR + 1)
                for month in range(1, 13) if f"{year}-{month:02d}" <= end}
    if set(raw) != expected:
        raise ValueError("Missing months in raw snapshot")
    return papers, plural_aliases(vocabulary), raw, monthly, excluded


def rank_terms(papers, aliases):
    windows = [period_months(TARGET_YEAR, CUTOFF_MONTH, lag) for lag in (0, 1)]
    counts, totals = [Counter(), Counter()], [0, 0]
    for paper in papers:
        month = paper.submitted.strftime("%Y-%m")
        for lag, window in enumerate(windows):
            if month in window and paper.abstract.strip():
                totals[lag] += 1
                # A set per paper merges repeated mentions and spelling variants.
                counts[lag].update(normalized_bigrams(paper.abstract, aliases))
    if min(totals) == 0:
        raise ValueError("Need nonempty comparison periods")
    words, phrases = normalized_exclusions(aliases)
    candidates, audit = [], []
    for term, current in sorted(counts[0].items()):
        if current < MIN_DOCUMENTS:
            continue
        reason = exclusion_reason(term, words, phrases)
        row = {"語句": term, "直近12か月件数": current, "直前12か月件数": counts[1][term],
               "件数差": current - counts[1][term]}
        audit.append({**row, "除外理由": reason})
        if not reason:
            candidates.append(row)
    ranked = sorted(candidates, key=lambda row: (-row["直近12か月件数"], row["語句"]))
    if len(ranked) < TOP:
        raise ValueError(f"Only {len(ranked)} candidates; cannot fill TOP{TOP} without changing rules")
    selected = [{"順位": i, **row} for i, row in enumerate(ranked[:TOP], 1)]
    selected_terms = {row["語句"] for row in selected}
    for row in audit:
        row["TOP100採用"] = "はい" if row["語句"] in selected_terms else "いいえ"
    return selected, audit, totals, windows


def write_csv(path, columns, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_summary(path, totals, windows, monthly, excluded_count, category):
    exclude_control = category in CONTROL_CATEGORIES
    filter_rule = (
        "題名または要旨に、以下の制御系語句が1つでもあれば論文を除外する。"
        "大文字・小文字、英字間ハイフン、末尾の複数形sを吸収する。"
        if exclude_control else "制御系語句や離散最適化キーワードによる論文の選別は行わない。"
    )
    corpus_note = f"{START_YEAR}年以降の主分類{category}を{sum(monthly.values()):,}件採用した。"
    if exclude_control:
        corpus_note += f"制御系語句による除外は{excluded_count:,}件。"
    lines = [f"# {category}: 論文数と2-gram件数TOP{TOP}", "",
             "## 対象論文数", "",
             "![対象論文の月別件数](overview/corpus_volume.png)", "",
             corpus_note, "",
             "## 件数TOP100と前年からの件数差", "",
             "![2-gram件数TOP100](overview/selected_changes.png)", "",
             f"直近: {windows[0][0]}〜{windows[0][-1]} ({totals[0]:,}論文)。",
             f"直前: {windows[1][0]}〜{windows[1][-1]} ({totals[1]:,}論文)。", "",
             "## ランキングの作り方", "",
             f"1. 主分類{category}だけを使う。副分類による追加除外は行わない。",
             "2. " + filter_rule,
             "3. 採用した論文の要旨から数式を除き、NFKC・小文字化、英字間ハイフンの空白化、単複形の統合を行う。",
             "4. 正規化後の隣接2語を抽出する。単語を削除して新しい隣接関係は作らない。同じ論文内の反復や異表記は合わせて1件と数える。",
             "5. 一般的な文章表現・定型句をanalysis_config.pyの編集可能なルールで除外する。",
             f"6. 直近12か月に{MIN_DOCUMENTS}論文以上で出現する語を候補に、直近の件数の降順でTOP{TOP}を採用する。同数は語句の辞書順。",
             "7. 直前12か月の同じ語の件数を数え、直近件数−直前件数を図に重ねる。増加順や減少順での選定、出現率の比較は行わない。", "",
             *(["除外語句:", "", ", ".join(f"`{phrase}`" for phrase in CONTROL_PHRASES), ""] if exclude_control else []),
             "## 図の読み方と集計上の注意", "",
             "棒の高さは直近の言及論文数、黒い横線は直前の件数。緑は増加部分、赤の斜線は直前から減った部分。",
             "各語の上に直近件数と件数差を表示する。25語ずつ横に並べ、上から順位1〜25、26〜50、51〜75、76〜100の4段。",
             "全段で1件あたりの縦幅と50件刻みの目盛を揃える。表示上限に比例して段の高さを変え、同じ件数は段をまたいでも同じ高さで示す。", "",
             "ハイフンを空白にするため、mixed-integer programmingからはmixed integerとinteger programmingの2組が得られる。",
             "単複形は推定した単数形がコーパスに存在する場合だけ統合し、analysis・biasなどを保護する。",
             "non-convexはnonconvexとして否定を保持する。strongly convexとstrong convexityなど派生形・同義語全般は統合しない。", "",
             *(["本文脈ではない背景説明の制御系語句でも論文が除外され得る。除外語を書かない制御論文は残る。"] if exclude_control else []),
             "一般表現の除外も意味理解による完全な分類ではない。各行を独立した研究分野や研究の質の順位とは解釈しない。",
             "open question・prior workなどの文章表現やtime algorithm・algorithm achieveなどの不完全な語句を両分類共通で除外する。lower bound・polynomial time・running timeなどの技術用語は残す。",
             "論文総数が増えると語句の件数も増えやすい。ここで示すのは絶対件数と件数差である。", "",
             "初回投稿月で期間を分け、取得時点の要旨を使う。版別の文章復元はしていない。",
             "取得済みXML・JSONLは変更せず、入力ハッシュと保存API応答の月別件数を照合した。独立した外部資料との収録件数照合はしていない。", ""]
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def analyze_category(category):
    from plot_overview import plot_corpus_volume, plot_selected

    source = DATA_DIRS[category] / "snapshot.jsonl"
    output = RESULT_DIRS[category]
    saved_config = json.loads((source.parent / "download_config.json").read_text(encoding="utf-8"))
    if (saved_config["primary_category"], saved_config["start_year"], saved_config["end_month"]) != (
            category, START_YEAR, END_MONTH):
        raise ValueError("Snapshot category or period differs from analysis_config.py")
    download = json.loads((source.parent / "download_manifest.json").read_text(encoding="utf-8"))
    with source.open("rb") as stream:
        source_hash = hashlib.file_digest(stream, "sha256").hexdigest()
    if download["status"] != "complete" or source_hash != download["snapshot_sha256"]:
        raise ValueError("Snapshot differs from the completed download")
    papers, aliases, raw, monthly, excluded = prepare_snapshot(source, category)
    # Old math.OC manifests used a category-specific column name.
    if dict(raw) != {row["month"]: row.get("primary_count", row.get("primary_math_oc"))
                     for row in download["monthly_audit"]}:
        raise ValueError("Raw monthly counts differ from saved API responses")
    ranked, audit, totals, windows = rank_terms(papers, aliases)
    output.mkdir(exist_ok=True)
    write_csv(output / "top100.csv", list(ranked[0]), ranked)
    write_csv(output / "selection_audit.csv", list(audit[0]), audit)
    write_csv(output / "excluded_papers.csv", ["論文ID", "初回投稿月", "一致した除外語句", "題名"], excluded)
    overview = output / "overview"
    overview.mkdir(exist_ok=True)
    plot_selected(ranked, totals, windows, overview, category)
    plot_corpus_volume(monthly, overview, category)
    write_summary(output / "summary.md", totals, windows, monthly, len(excluded), category)
    # Record measured provenance only; editable rules live in analysis_config.py.
    files = ("analysis_config.py", "run_analysis.py", "text_processing.py", "plot_overview.py")
    manifest = {"source_sha256": source_hash,
                "comparison_documents": totals, "monthly_documents": dict(sorted(monthly.items())),
                "raw_documents": sum(raw.values()), "excluded_documents": len(excluded),
                "code_sha256": {name: hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest()
                                for name in files}}
    (output / "compact_manifest.json").write_text(json.dumps(
        manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def main():
    assert 1 <= CUTOFF_MONTH <= 12 and TOP > 0 and MIN_DOCUMENTS > 0
    assert f"{START_YEAR}-01" <= period_months(TARGET_YEAR, CUTOFF_MONTH, 1)[0], "Need two full periods"
    # Detect missing downloads before overwriting either category's existing report.
    for category in CATEGORIES:
        for name in ("snapshot.jsonl", "download_config.json", "download_manifest.json"):
            if not (DATA_DIRS[category] / name).is_file():
                raise FileNotFoundError(f"{category}: missing {name}; complete fetch_metadata.py first")
    for category in CATEGORIES:
        print(f"=== {category} ===", flush=True)
        analyze_category(category)


if __name__ == "__main__":
    main()
