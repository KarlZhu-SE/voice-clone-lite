# voice-clone-lite Implementation Plan

## Goal Description
Create a Zero-Shot Voice Cloning web application (`voice-clone-lite`).
The app will use `FastAPI` for the backend and `Coqui TTS` (specifically `XTTSv2`) to provide high-quality zero-shot text-to-speech synthesis using only a short reference audio clip from the user, without needing to train a full model. The frontend will be a sleek, modern, glassmorphism-styled HTML/JS single-page app.

## User Review Required
- **[IMPORTANT]** This app requires an Nvidia GPU with CUDA installed. The `TTS` library is heavy (~1-2GB for the XTTSv2 model), and downloading it on the first run might take a while depending on network speed.
- The project will be created at `d:\OneDrive\Work\Projects\voice-clone-lite`.

## Proposed Changes

### Setup
#### [NEW] `d:\OneDrive\Work\Projects\voice-clone-lite\requirements.txt`
Dependencies: `fastapi`, `uvicorn`, `python-multipart`, `TTS`, `torch`, `torchaudio`.

### Backend
#### [NEW] `d:\OneDrive\Work\Projects\voice-clone-lite\main.py`
FastAPI application containing:
- An endpoint `/upload` to accept a `.wav` reference audio.
- An endpoint `/synthesize` that takes text and the uploaded audio path, calls `TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2").tts_to_file()`, and returns the synthesized audio file.
- Static file mounting for the frontend.

### Frontend
#### [NEW] `d:\OneDrive\Work\Projects\voice-clone-lite\static\index.html`
Structure for the uploader, text area, and audio player.
#### [NEW] `d:\OneDrive\Work\Projects\voice-clone-lite\static\style.css`
Premium Glassmorphism styling (dark mode, blur effects, smooth transitions).
#### [NEW] `d:\OneDrive\Work\Projects\voice-clone-lite\static\app.js`
Logic to handle file uploads, API requests, and audio playback.

## Verification Plan

### Automated Tests
- Run `python -m uvicorn main:app --reload` to ensure the server starts correctly and downloads the XTTS model.
- (No traditional unit tests constructed yet since the core is XTTSv2, we will test the integration manually).

### Manual Verification
- Open `http://localhost:8000` in the browser.
- Upload a user sample `.wav` file (10s clear voice).
- Input sample text and click synthesize.
- Verify that the resulting audio sounds like the requested voice.
