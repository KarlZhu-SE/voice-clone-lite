import os
import uuid
import torch
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from core import VoiceCloner

# Agree to Coqui TOS so it downloads automatically without prompting
os.environ["COQUI_TOS_AGREED"] = "1"

app = FastAPI(title="Voice Clone Lite Backend")

# Enable CORS (useful if serving frontend locally)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure directories exist
os.makedirs("static", exist_ok=True)
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# Initialize the global cloner
cloner = VoiceCloner()

@app.on_event("startup")
def load_model():
    print("=======\nInitializing Voice Cloner...\n=======")
    try:
        cloner.load()
        print("=======\nModel loaded successfully!\n=======")
    except Exception as e:
        print(f"=======\nModel loading exception: {e}\n=======")

@app.post("/api/synthesize")
async def synthesize_voice(
    text: str = Form(...),
    language: str = Form("zh-cn"),
    reference_audio: UploadFile = File(...)
):
    """
    Endpoint that accepts text, a language tag (e.g., 'zh-cn', 'en'),
    and a short (3-10s) clear 16-bit WAV reference audio file of a person's voice.
    Returns the synthesized WAV audio.
    """
    if not cloner.tts:
        return JSONResponse(status_code=500, content={"error": "TTS Engine is not initialized. Model is still downloading/loading or failed."})

    # Basic file validation
    if not reference_audio.filename.lower().endswith(('.wav', '.mp3', '.flac', '.ogg')):
         return JSONResponse(status_code=400, content={"error": "Unsupported audio file type. Please upload a WAV/MP3."})

    # Save the reference audio upload
    temp_id = uuid.uuid4().hex[:8]
    ref_filename = os.path.basename(reference_audio.filename)
    ref_path = os.path.join("uploads", f"{temp_id}_{ref_filename}")
    
    try:
        with open(ref_path, "wb") as f:
            f.write(await reference_audio.read())

        # Generate output path
        out_filename = os.path.join("outputs", f"output_{temp_id}.wav")

        print(f"Synthesizing text: '{text[:20]}...' with language '{language}'")
        
        # Run inference using the cloner
        cloner.synthesize(
            text=text,
            speaker_wav=ref_path,
            language=language,
            output_path=out_filename
        )
        
        print("Synthesis complete!")
        # Return the generated file
        return FileResponse(out_filename, media_type="audio/wav", filename="synthesized_audio.wav")
    except Exception as e:
        error_msg = str(e)
        print(f"Synthesis failed: {error_msg}")
        
        # Specific check for Blackwell architecture mismatch (keeping this for robustness)
        if "no kernel image is available" in error_msg or "sm_120" in error_msg:
             return JSONResponse(status_code=500, content={
                 "error": "GPU Architecture Mismatch (Blackwell/RTX 50-series).",
                 "details": "Your GPU is too new for the installed PyTorch. Please install PyTorch 2.10.0+cu128 (Nightly) or newer."
             })
             
        return JSONResponse(status_code=500, content={"error": f"Synthesis failed: {error_msg}"})

# Mount static folder (after /api routes to prevent shadowing)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    # If run directly via python main.py
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
