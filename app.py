from fastapi import FastAPI, UploadFile, File

app = FastAPI(title="OpenPack Temporal VLM API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)) -> dict:
    # Placeholder baseline response to satisfy schema.
    # Replace with actual model inference in Phase 1.
    return {
        "clip_id": file.filename,
        "dominant_operation": "Unknown",
        "temporal_segment": {"start_frame": 0, "end_frame": 0},
        "anticipated_next_operation": "Unknown",
        "confidence": 0.0,
    }
