"""Plot a completed offline run using the existing Matplotlib installation."""

from contextlib import closing
import heapq
import json
from pathlib import Path
import sqlite3

from table_labels import FIELD_LABELS, read_comparisons
from trend_analysis import period_months


ROOT = Path(__file__).resolve().parent
RUN_DIRECTORY = ROOT / "results" / "2026-10-rolling12-math-oc"
FIELD = "abstract"
N_GRAM = 2
TOP_PER_DIRECTION = 3
FONT_FAMILIES = ("Yu Gothic", "Meiryo", "Noto Sans CJK JP", "IPAexGothic", "MS Gothic")


def japanese_font() -> str:
    from matplotlib import font_manager

    available = set(font_manager.get_font_names())
    for family in FONT_FAMILIES:
        if family in available:
            return family
    raise RuntimeError("日本語フォントが見つかりません。既存フォントをFONT_FAMILIESに指定してください")


def rolling_rates(months: list[str], counts: dict[str, int],
                  denominators: dict[str, int]) -> list[float]:
    """Pool counts; an unweighted mean of monthly percentages has different meaning."""
    rates = []
    for month in months:
        year, number = map(int, month.split("-"))
        window = period_months(year, number)
        if any(m not in denominators for m in window):
            rates.append(float("nan"))
        else:
            total = sum(denominators[m] for m in window)
            rates.append(sum(counts.get(m, 0) for m in window) / total * 10000)
    return rates


def plot_run(directory: Path, field: str = FIELD, n: int = N_GRAM,
             top: int = TOP_PER_DIRECTION) -> Path:
    import matplotlib
    from matplotlib import pyplot as plt
    from matplotlib.text import Text

    if field not in {"title", "abstract"} or n not in (1, 2, 3) or top < 1:
        raise ValueError("Invalid field, n or top")
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    if manifest["status"] != "complete":
        raise ValueError("Analysis must be complete before plotting")
    settings = manifest["settings"]
    target = settings["target_year"]

    def candidates():
        for row in read_comparisons(directory / "comparisons.csv"):
            if row["field"] == field and int(row["n"]) == n and int(row["baseline_lag"]) == 1:
                yield row

    rising = heapq.nlargest(top, (r for r in candidates() if r["share_direction"] == "増加"),
                            key=lambda r: (float(r["delta_per_10k"]), r["term"]))
    falling = heapq.nsmallest(top, (r for r in candidates() if r["share_direction"] == "減少"),
                             key=lambda r: (float(r["delta_per_10k"]), r["term"]))
    selected = rising + falling
    if not selected:
        raise ValueError("No increasing or decreasing candidates for this selection")
    family = japanese_font()
    output = directory / f"plots-{field}-{n}gram-top{top}"
    output.mkdir(exist_ok=False)
    figure, axes = plt.subplots(4, 1, figsize=(13, 15), layout="constrained")
    try:
        with closing(sqlite3.connect(
            (directory / "corpus.sqlite3").resolve().as_uri() + "?mode=ro", uri=True
        )) as db:
            months = [f"{year}-{month:02d}"
                      for year in range(settings["start_year"], target + 1)
                      for month in range(1, (settings["cutoff_month"] if year == target else 12) + 1)]
            denominators = dict(db.execute(
                "SELECT month, documents FROM denominators WHERE field = ?", (field,)))
            for index, row in enumerate(selected):
                term = row["term"]
                counts = dict(db.execute(
                    "SELECT month, documents FROM counts WHERE field = ? AND n = ? AND term = ?",
                    (field, n, term)))
                color = f"C{index % 10}"
                # Missing corpus coverage must break a line rather than become zero.
                axes[0].plot(months, [counts.get(m, 0) if m in denominators else float("nan")
                                     for m in months],
                             label=term, color=color)
                axes[1].plot(months, rolling_rates(months, counts, denominators),
                             label=term, color=color)
        axes[0].set_ylabel("月別の出現論文数")
        axes[1].set_ylabel("直近12か月の出現率\n(1万論文当たり)")
        for axis in axes[:2]:
            axis.set_xticks(range(0, len(months), 6), months[::6], rotation=45)
            axis.set_xlabel("初回投稿月")
            axis.legend(loc="upper left", fontsize="small")
            axis.grid(alpha=0.2)
        axes[2].barh([row["term"] for row in selected],
                     [float(row["delta_per_10k"]) for row in selected],
                     color=[f"C{i % 10}" for i in range(len(selected))])
        axes[2].axvline(0, color="black", linewidth=0.7)
        axes[2].set_xlabel("出現率の差(1万論文当たり)")
        axes[3].barh([row["term"] for row in selected],
                     [int(row["delta_count"]) for row in selected],
                     color=[f"C{i % 10}" for i in range(len(selected))])
        axes[3].axvline(0, color="black", linewidth=0.7)
        axes[3].set_xlabel("出現論文数の差")
        row = selected[0]
        comparison = (f"直近: {row['current_start']}〜{row['current_end']} / "
                      f"比較: {row['previous_start']}〜{row['previous_end']}")
        scope = ", ".join(settings["categories"])
        figure.suptitle(f"arXiv 主分類 {scope} / {FIELD_LABELS[field]} / {n}語の連続表現\n"
                       f"{comparison}\n出現率の増加・減少から候補を選択(統計的検定なし)")
        for text in figure.findobj(match=Text):
            text.set_fontfamily(family)
        # Embed glyph paths in SVG so sharing the figure does not require the same font.
        with matplotlib.rc_context({"svg.fonttype": "path"}):
            figure.savefig(output / "trends.png", dpi=160)
            figure.savefig(output / "trends.svg")
    finally:
        plt.close(figure)
    (output / "selection.json").write_text(json.dumps(
        {"field": field, "n": n, "top": top, "matplotlib": matplotlib.__version__,
         "font_family": family,
         "selected": selected}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return output


def main() -> None:
    plot_run(RUN_DIRECTORY)


if __name__ == "__main__":
    main()
