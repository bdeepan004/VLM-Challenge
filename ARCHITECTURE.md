# ARCHITECTURE

## 1) Model Selection Defense
Selected model: **Qwen2-VL-2B-Instruct**.

| Model | Est. 4-bit VRAM | Fit on T4 | Notes |
|---|---:|---|---|
| Qwen2-VL-2B | ~5-7 GB | Yes | Best for free-tier reliability |
| LLaVA-NeXT-Video-7B | ~10-14 GB | Risky | Better baseline, higher memory |
| VideoLLaMA2-7B | ~12-15 GB | Risky | Strong but less documented |

Reason: stable under Kaggle constraints with LoRA + checkpointing.

## 2) Frame Sampling Rationale
Strategy: **fixed-stride temporal overlap near boundaries**.

Why not uniform: uniform can miss transition moments where operation changes.

ASCII view:

```
Time ----->
[Box Setup.........][Tape....][Put Items......]
          ^^^^^^^ overlap clip windows ^^^^^^^
          sample points denser around transitions
```

Clips are centered around ±0.5s of annotation boundaries, then sampled into 8 frames.

## 3) Failure Mode Analysis
Most likely confusion: **Tape vs Pack**.

Hypothesis:
- Visual similarity in hand motion and object proximity
- Ambiguous short boundary snippets where one action ends and next begins
- Occlusion in frontal-view Kinect perspective
