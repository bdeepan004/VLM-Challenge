# START HERE (Absolute Beginner, From Scratch)

You said you are a beginner, so this guide assumes **zero setup knowledge**.

---

## How this guide works
- We do **one small step at a time**.
- After each step, you should stop and check output.
- Then reply to me: **"Done Step X"** or share the error.
- I will give the next step only after that.

---

## STEP 1 — Install required software (your own laptop)

You need these tools installed:

1) **Git**
- Windows: https://git-scm.com/download/win
- Mac: `xcode-select --install` (or install git from website)
- Linux: `sudo apt update && sudo apt install -y git`

2) **Python 3.11+**
- Download: https://www.python.org/downloads/
- While installing on Windows, tick: **Add Python to PATH**

3) **VS Code** (recommended editor)
- https://code.visualstudio.com/

4) **Docker Desktop** (for Phase 1 API container)
- https://www.docker.com/products/docker-desktop/
- After install, open Docker Desktop and wait until it says it is running.

---

## STEP 2 — Open terminal in the project folder

### If your project is already downloaded
Open terminal in this folder:

```bash
/workspace/VLM-Challenge
```

### If not downloaded yet (clone from GitHub)
Run:

```bash
git clone <YOUR_GITHUB_REPO_URL>
cd VLM-Challenge
```

### How to open terminal
- Windows: open **Git Bash** or **PowerShell**
- Mac/Linux: open **Terminal**

Check you are in correct folder:

```bash
pwd
```

Expected output should end with `VLM-Challenge`.

---

## STEP 3 — Create Python virtual environment (safe workspace)

Run inside `VLM-Challenge` folder:

```bash
python -m venv .venv
```

Activate it:

- Windows (PowerShell):
```bash
.\.venv\Scripts\Activate.ps1
```

- Windows (Git Bash):
```bash
source .venv/Scripts/activate
```

- Mac/Linux:
```bash
source .venv/bin/activate
```

You should see `(.venv)` at terminal start.

---

## STEP 4 — Install local Python dependencies

Run:

```bash
pip install --upgrade pip
pip install fastapi uvicorn python-multipart pydantic
```

Quick test:

```bash
python -c "import fastapi; print('fastapi ok')"
```

Expected: `fastapi ok`

---

## STEP 5 — Run API without Docker first (easiest)

Run:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Keep this terminal open. You should see server started logs.

Open another terminal in same folder and run:

```bash
curl http://localhost:8000/health
```

Expected output:

```json
{"status":"ok"}
```

Now test predict endpoint with any file (can be txt/mp4 for now):

```bash
curl -X POST -F "file=@START_HERE.md" http://localhost:8000/predict
```

Expected JSON with fields:
- `clip_id`
- `dominant_operation`
- `temporal_segment`
- `anticipated_next_operation`
- `confidence`

---

## STEP 6 — Run with Docker (assignment requirement)

Stop uvicorn if running (`Ctrl+C`).

Run:

```bash
docker compose up --build
```

Then test:

```bash
curl http://localhost:8000/health
```

If Docker fails to start, send me exact error text.

---

## STEP 7 — Generate 20 sample training files

Run:

```bash
python data_pipeline.py
```

Check count:

```bash
python - <<'PY'
from pathlib import Path
files = list(Path('training_data_samples').glob('*.json'))
print('count =', len(files))
PY
```

Expected: `count = 20`

---

## STEP 8 — Test evaluation script

Create test input and run evaluator:

```bash
python - <<'PY'
import json
sample = [{
    "pred": {
        "dominant_operation": "Tape",
        "temporal_segment": {"start_frame": 10, "end_frame": 50},
        "anticipated_next_operation": "Put Items"
    },
    "gt": {
        "dominant_operation": "Tape",
        "temporal_segment": {"start_frame": 12, "end_frame": 48},
        "anticipated_next_operation": "Put Items"
    }
}]
open('eval_sample.json', 'w').write(json.dumps(sample))
print('eval_sample.json created')
PY

python evaluate.py --input eval_sample.json --output results.json
cat results.json
```

---

## STEP 9 — What to do after setup is successful

Once Steps 1–8 work, start the real assignment flow:

1. Replace dummy API logic in `app.py` with actual model inference
2. Connect `data_pipeline.py` to real OpenPack data + subject splits
3. Run `finetune.ipynb` on Kaggle/GCP with 4-bit QLoRA
4. Evaluate base vs fine-tuned on U0108 (30 clips)
5. Fill real `results.json`
6. Complete `ARCHITECTURE.md` and `AGENTS.md`

---

## What you should send me now

Reply with ONLY one of these:
- `Done Step 1`
- `Done Step 1-2`
- `I am stuck at Step X: <paste error>`

Then I will guide you to next step.
