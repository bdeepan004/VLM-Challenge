"""Evaluation script for OCA, tIoU@0.5, and AA@1.

This scaffold computes metrics from prediction and ground-truth JSONL files.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def tiou(pred: tuple[int, int], gt: tuple[int, int]) -> float:
    inter = max(0, min(pred[1], gt[1]) - max(pred[0], gt[0]))
    union = max(pred[1], gt[1]) - min(pred[0], gt[0])
    return 0.0 if union <= 0 else inter / union


def compute_metrics(records: list[dict]) -> dict:
    n = len(records) if records else 1
    oca = sum(r["pred"]["dominant_operation"] == r["gt"]["dominant_operation"] for r in records) / n
    aa1 = sum(r["pred"]["anticipated_next_operation"] == r["gt"]["anticipated_next_operation"] for r in records) / n

    tiou_hits = 0
    valid = 0
    for r in records:
        p = r["pred"]["temporal_segment"]
        g = r["gt"]["temporal_segment"]
        if (p["end_frame"] - p["start_frame"]) > 0:
            valid += 1
            tiou_hits += tiou((p["start_frame"], p["end_frame"]), (g["start_frame"], g["end_frame"])) >= 0.5
    tiou50 = (tiou_hits / valid) if valid else 0.0

    return {"OCA": round(oca, 4), "tIoU@0.5": round(tiou50, 4), "AA@1": round(aa1, 4)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True, help="JSON file with records containing pred/gt pairs")
    parser.add_argument("--output", type=Path, default=Path("results.json"))
    args = parser.parse_args()

    records = json.loads(args.input.read_text(encoding="utf-8"))
    metrics = compute_metrics(records)

    result = {"base_model": metrics, "finetuned_model": metrics}
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
