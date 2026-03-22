import os
import torch
from TTS.api import TTS

def setup_patches():
    """Apply necessary patches for newer PyTorch and torchaudio versions."""
    # Patch torch.load for compatibility with weights_only=True in newer torch versions
    original_load = torch.load
    def safe_load(*args, **kwargs):
        kwargs['weights_only'] = False
        return original_load(*args, **kwargs)
    torch.load = safe_load

    # Patch torchaudio.load to use soundfile (avoids torchcodec dependency in 2.10+)
    try:
        import soundfile as sf
        import torchaudio
        def mock_load(path, **kwargs):
            data, sr = sf.read(path)
            # Convert to torch tensor [channels, samples]
            return torch.from_numpy(data).float().unsqueeze(0), sr
        torchaudio.load = mock_load
    except ImportError:
        print("Warning: soundfile or torchaudio not installed. Audio loading might fail.")

class VoiceCloner:
    def __init__(self, model_path=None):
        # Allow forcing CPU via environment variable
        self.force_cpu = os.environ.get("FORCE_CPU", "0") == "1"
        self.device = "cuda" if (torch.cuda.is_available() and not self.force_cpu) else "cpu"
        
        # Priority: 1. Argument, 2. Env Var, 3. Standard 'models/' folder, 4. Local dev path
        self.model_path = model_path or os.environ.get("XTTS_MODEL_PATH")
        if not self.model_path:
            if os.path.exists("models/XTTS-v2"):
                self.model_path = "models/XTTS-v2"
            else:
                self.model_path = "d:/OneDrive/Work/Projects/XTTS-v2"  # User specific fallback
        
        self.tts = None
        
        if not os.path.exists(self.model_path):
            print(f"Warning: Model path {self.model_path} does not exist.")
            
    def load(self):
        if self.tts is not None:
            return
            
        print(f"Loading XTTSv2 from {self.model_path} onto {self.device}...")
        setup_patches()
        
        config_path = os.path.join(self.model_path, "config.json")
        self.tts = TTS(
            model_path=self.model_path, 
            config_path=config_path, 
            progress_bar=False
        ).to(self.device)
        print("Model loaded successfully.")

    def synthesize(self, text, speaker_wav, language="zh-cn", output_path="output.wav"):
        if self.tts is None:
            self.load()
            
        self.tts.tts_to_file(
            text=text,
            speaker_wav=speaker_wav,
            language=language,
            file_path=output_path
        )
        return output_path
