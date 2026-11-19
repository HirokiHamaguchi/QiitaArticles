"""Edit these constants after preparing and inspecting a local metadata snapshot."""

from pathlib import Path

from trend_analysis import Settings, run


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "math-oc-2020-through-2026-10" / "snapshot.jsonl"
OUTPUT = ROOT / "results" / "2026-10-rolling12-math-oc"
SETTINGS = Settings(
    start_year=2020,
    categories=("math.OC",),
    category_mode="primary",
    # Deliberately unset: a recent maximum submission date does not prove coverage.
    complete_through=None,
    source_note="",
)


def main() -> None:
    run(SOURCE, OUTPUT, SETTINGS)


if __name__ == "__main__":
    main()
