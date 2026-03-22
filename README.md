# Voice Clone Lite

A lightweight, zero-shot voice cloning web application and CLI based on Coqui TTS (XTTS-v2).

## Features

- **Zero-Shot Voice Cloning**: Clone any voice with just a 3-10 second reference audio.
- **Modern Web Interface**: Glassmorphism design with real-time status updates.
- **CLI Tool**: Perform voice cloning directly from your terminal.
- **Chinese/English Support**: Optimized for multi-lingual synthesis.
- **Next-Gen GPU Support**: Built-in compatibility for NVIDIA RTX 50-series (Blackwell) via PyTorch 2.10.0+cu128.

## Installation

### Prerequisites

- Python 3.10+
- FFmpeg (for audio processing)
- NVIDIA GPU with CUDA 12.4+ (Optional, but recommended)

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/voice-clone-lite.git
   cd voice-clone-lite
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   **Note for Blackwell users**:
   You may need specific PyTorch wheels for full GPU acceleration. See the troubleshooting section.

## Usage

### Web Interface

Start the backend server:

```bash
python main.py
```

**Forcing CPU mode** (e.g., if GPU memory is low or for compatibility):
```bash
set FORCE_CPU=1 && python main.py
```

Then open `http://localhost:8000` in your browser.

### CLI

Clone a voice from the command line:

```bash
python cli.py --text "你好，这是我的克隆声音。" --ref samples/speaker.wav --out output.wav --lang zh-cn
```

**CLI CPU mode**:
```bash
set FORCE_CPU=1 && python cli.py --text "Hello world" --ref ref.wav --out out.wav
```

## Model Preparation

Download the [XTTS-v2](https://huggingface.co/coqui/XTTS-v2) model files and place them in a `models/XTTS-v2` directory within the project.

## Project Structure

- `main.py`: FastAPI backend and Web server.
- `cli.py`: Command-line interface.
- `core.py`: Shared inference and model loading logic.
- `static/`: Frontend assets (HTML/JS/CSS).

## License

MIT
