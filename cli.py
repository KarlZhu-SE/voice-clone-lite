import argparse
import os
import sys
import uuid
from core import VoiceCloner

def main():
    parser = argparse.ArgumentParser(description="Voice Clone Lite CLI")
    parser.add_argument("--text", type=str, required=True, help="Text to synthesize")
    parser.add_argument("--ref", type=str, required=True, help="Path to reference WAV file")
    parser.add_argument("--out", type=str, default="output.wav", help="Output WAV path")
    parser.add_argument("--lang", type=str, default="zh-cn", help="Language (e.g., zh-cn, en)")
    parser.add_argument("--model", type=str, help="Path to XTTS-v2 model directory")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.ref):
        print(f"Error: Reference file {args.ref} not found.")
        sys.exit(1)
        
    # Ensure output directory exists
    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        
    cloner = VoiceCloner(model_path=args.model)
    
    try:
        print("Initializing XTTS...")
        cloner.load()
        print(f"Synthesizing to {args.out}...")
        cloner.synthesize(
            text=args.text,
            speaker_wav=args.ref,
            language=args.lang,
            output_path=args.out
        )
        print(f"Successfully generated: {args.out}")
    except Exception as e:
        print(f"Synthesis failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
