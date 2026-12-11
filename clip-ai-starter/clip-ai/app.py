import os, uuid, json, shutil, subprocess, threading
from pathlib import Path
from typing import Dict, Any
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

BASE = Path(__file__).parent
DATA = BASE / "data"
UPLOADS = DATA / "uploads"
JOBS = DATA / "jobs"
CLIPS = DATA / "clips"
for p in (UPLOADS, JOBS, CLIPS):
    p.mkdir(parents=True, exist_ok=True)

MAX_MB = int(os.getenv("MAX_UPLOAD_MB", "800"))
CLIP_SECONDS = int(os.getenv("CLIP_SECONDS", "45"))
jobs: Dict[str, Dict[str, Any]] = {}
app = FastAPI(title="Clip AI")

def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError((result.stderr or "FFmpeg failed")[-1800:])
    return result.stdout

def duration(path: Path) -> float:
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=noprint_wrappers=1:nokey=1", str(path)])
    return max(0.0, float(out.strip()))

def make_clips(job_id: str, source: Path):
    try:
        jobs[job_id]["status"] = "processing"
        total = duration(source)
        if total < 3:
            raise ValueError("This video is too short to clip.")
        # Three spaced windows, capped at configured duration.
        seg = min(CLIP_SECONDS, max(3, total / 3))
        starts = [max(0, total * 0.12),
                  max(0, (total - seg) / 2),
                  max(0, total - seg - total * 0.08)]
        # Avoid duplicate/overlapping starts on short source videos.
        starts = sorted(set(round(min(s, max(0, total-seg)), 2) for s in starts))
        while len(starts) < 3:
            candidate = max(0, min(total-seg, (len(starts)+1) * max(1, (total-seg)/3)))
            if round(candidate, 2) not in starts:
                starts.append(round(candidate, 2))
            else:
                break
        starts = sorted(starts)[:3]
        results = []
        for idx, start in enumerate(starts, 1):
            out = CLIPS / f"{job_id}-{idx}.mp4"
            # Scale/crop to portrait 9:16, keeping the center of the frame.
            vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
            run(["ffmpeg", "-y", "-ss", str(start), "-i", str(source),
                 "-t", str(min(seg, total-start)), "-vf", vf,
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                 "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)])
            results.append({"title": f"Clip {idx}", "start": round(start, 1),
                            "duration": round(min(seg, total-start), 1),
                            "url": f"/clips/{out.name}"})
            jobs[job_id]["clips"] = results.copy()
        jobs[job_id]["status"] = "complete"
    except Exception as e:
        jobs[job_id]["status"] = "error"
        jobs[job_id]["error"] = str(e)

@app.get("/api/health")
def health():
    return {"ok": True, "service": "Clip AI"}

@app.post("/api/jobs")
async def create_job(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(400, "Choose a video file.")
    ext = Path(file.filename).suffix.lower()
    if ext not in {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"}:
        raise HTTPException(400, "Use MP4, MOV, MKV, WEBM, M4V or AVI.")
    job_id = uuid.uuid4().hex[:12]
    dest = UPLOADS / f"{job_id}{ext}"
    size = 0
    try:
        with dest.open("wb") as f:
            while chunk := await file.read(1024 * 1024):
                size += len(chunk)
                if size > MAX_MB * 1024 * 1024:
                    f.close()
                    dest.unlink(missing_ok=True)
                    raise HTTPException(413, f"Maximum upload size is {MAX_MB} MB.")
                f.write(chunk)
    finally:
        await file.close()
    jobs[job_id] = {"id": job_id, "status": "queued", "clips": [], "error": None}
    threading.Thread(target=make_clips, args=(job_id, dest), daemon=True).start()
    return {"id": job_id, "status": "queued"}

@app.get("/api/jobs/{job_id}")
def get_job(job_id: str):
    if job_id not in jobs:
        raise HTTPException(404, "Job not found. Jobs are kept in memory until the server restarts.")
    return jobs[job_id]

app.mount("/clips", StaticFiles(directory=str(CLIPS)), name="clips")
app.mount("/", StaticFiles(directory=str(BASE / "static"), html=True), name="static")
