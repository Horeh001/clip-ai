# Clip AI

A private, self-hostable starter app for turning videos you own or have permission to edit into three vertical clips.

## What works
- Upload a video file from your computer.
- Create three vertical 9:16 clips.
- Preview and download each result.
- Background processing with job status.

## Important limitations
This first working version creates three evenly spaced segments. It does **not** yet use an AI model to judge which moments are most interesting, add animated captions, or track faces. Those are later upgrades.
It accepts uploaded video files only. It does not download videos from YouTube or bypass platform restrictions. Use files you own or have permission to repurpose.

## Run locally with Docker
1. Install Docker Desktop and make sure its engine is running.
2. Open a terminal in this folder.
3. Run: `docker compose up --build`
4. Open `http://localhost:8000`.

If Docker cannot start on your computer, use a hosting service that supports Docker and persistent storage. Keep the deployment private and add authentication before exposing it to the internet.

## Storage
Uploaded originals and generated clips are stored in `data/`. Do not delete this folder while jobs are running.
