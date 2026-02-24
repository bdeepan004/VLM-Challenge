"""OpenPack data pipeline scaffold.

Implements fixed-stride temporal overlap sampling focused around operation boundaries.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


@dataclass
class TrainingSample:
    clip_id: str
    frames: list[str]
    prompt: str
    target: dict


def boundary_window(start_frame: int, end_frame: int, fps: int = 25, seconds: float = 0.5) -> tuple[int, int]:
    margin = int(fps * seconds)
    return max(0, start_frame - margin), end_frame + margin


def overlapping_indices(start: int, end: int, stride: int = 2, max_frames: int = 8) -> list[int]:
    idx = list(range(start, end + 1, stride))
    if len(idx) > max_frames:
        step = max(1, len(idx) // max_frames)
        idx = idx[::step][:max_frames]
    return idx


def write_sample(sample: TrainingSample, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    sample_path = out_dir / f"{sample.clip_id}.json"
    sample_path.write_text(json.dumps(asdict(sample), indent=2), encoding="utf-8")


def generate_demo_samples(out_dir: str = "training_data_samples", count: int = 20) -> None:
    prompt = (
        "You are a temporal logistics assistant. Given sampled frames from a 5-second clip, "
        "predict dominant operation, temporal segment, and anticipated next operation."
    )
    base_target = {
        "dominant_operation": "Tape",
        "temporal_segment": {"start_frame": 14, "end_frame": 98},
        "anticipated_next_operation": "Put Items",
        "confidence": 0.87,
    }

    out = Path(out_dir)
    for i in range(count):
        sample = TrainingSample(
            clip_id=f"U0108_S0500_t{35+i:04d}",
            frames=[f"frame_{j:04d}.jpg" for j in overlapping_indices(0, 100, stride=3, max_frames=8)],
            prompt=prompt,
            target=base_target,
        )
        write_sample(sample, out)


if __name__ == "__main__":
    generate_demo_samples()
    print("Wrote demo training samples to training_data_samples/")
