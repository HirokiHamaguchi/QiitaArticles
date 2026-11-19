"""Japanese labels at the CSV boundary; internal keys remain stable."""

import csv
from pathlib import Path


FIELD_LABELS = {"abstract": "要旨", "title": "題名"}
CSV_LABELS = {
    "field": "対象文章", "n": "連続語数", "term": "語句", "month": "投稿月",
    "documents": "論文数", "primary_category": "主分類",
    "baseline_lag": "比較先(何期前)",
    "current_start": "直近期間の開始月", "current_end": "直近期間の終了月",
    "previous_start": "比較期間の開始月", "previous_end": "比較期間の終了月",
    "count_current": "直近期間の出現論文数", "count_previous": "比較期間の出現論文数",
    "total_current": "直近期間の分母", "total_previous": "比較期間の分母",
    "delta_count": "出現論文数の差", "per_10k_current": "直近期間の出現率(1万論文当たり)",
    "per_10k_previous": "比較期間の出現率(1万論文当たり)",
    "delta_per_10k": "出現率の差(1万論文当たり)", "rate_ratio": "出現率の倍率",
    "log2_rate_ratio_smoothed": "平滑化した出現率比のlog2",
    "excess_documents": "比較期間の割合を基準とした超過論文数",
    "share_direction": "割合の増減", "count_direction": "件数の増減",
}


def read_comparisons(path: Path):
    reverse = {value: key for key, value in CSV_LABELS.items()}
    fields = {value: key for key, value in FIELD_LABELS.items()}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            decoded = {reverse[key]: value for key, value in row.items()}
            decoded["field"] = fields[decoded["field"]]
            yield decoded
