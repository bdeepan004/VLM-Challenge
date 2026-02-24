# VLM Challenge — Beginner-to-Execution Guide

If you're starting from zero, follow this exact order.

## 0) What you are building
You need one system that does 3 things from a 5-second warehouse clip:
1. Classify current operation (`dominant_operation`)
2. Localize start/end frames (`temporal_segment`)
3. Predict next operation (`anticipated_next_operation`)

## 1) Pick model + compute (fastest safe path)
- **Model:** `Qwen2-VL-2B-Instruct`
- **Fine-tune style:** 4-bit QLoRA + gradient checkpointing
- **Compute:** Kaggle T4 first; GCP A100 if available

Why: lowest failure risk with free hardware and strong docs.

## 2) Repository workflow (do this now)
Use these milestones:
- Hour 0–4: Docker API + baseline inference
- Hour 4–12: OpenPack pipeline + 20 sample training pairs
- Hour 12–20: QLoRA notebook + checkpoints
- Hour 20–24: evaluation + docs polishing

Commit around hours **4 / 12 / 20 / 24**.

## 3) Execute each phase

### Phase 1 — API deployment
1. Build and run:
   ```bash
   docker compose up --build
   ```
2. Test endpoint:
   ```bash
   curl -X POST -F "file=@sample.mp4" http://localhost:8000/predict
   ```
3. Return required JSON schema.

### Phase 2 — data pipeline
1. Download OpenPack and split by subjects:
   - Train: U0101–U0106
   - Val: U0107
   - Test: U0108
2. Normalize video:
   ```bash
   ffmpeg -i input.avi -vf "scale=336:336,fps=25" -c:v libx264 output.mp4
   ```
3. Extract boundary-focused clips and frame samples using fixed-stride overlap.
4. Write 20 examples under `training_data_samples/`.

### Phase 3 — fine-tuning notebook
Must include:
- 4-bit load (`bitsandbytes`)
- LoRA adapters
- gradient checkpointing flags
- `save_steps=50`
- `resume_from_checkpoint=True`
- required `# VRAM MATH` cell

### Phase 4 — evaluation
Evaluate base vs finetuned on 30 clips from U0108:
- OCA
- tIoU@0.5
- AA@1

Output `results.json`.

## 4) Minimum success criteria
- `docker compose up` works
- `evaluate.py` runs and writes result JSON
- AA@1 and tIoU improve from base to finetuned
- `ARCHITECTURE.md` explains model choice, frame sampling, failure mode
- `AGENTS.md` logs all AI assistance + commit hashes

## 5) Daily execution checklist
- [ ] API returns valid schema
- [ ] OpenPack splits correct
- [ ] 20 sample pairs committed
- [ ] Notebook includes VRAM math + GPU logs
- [ ] results.json filled with real numbers
- [ ] Docs complete and consistent

---
If you want, next I can help you run this **step-by-step interactively** (Phase 1 first) and provide exact commands and code for each stage.
