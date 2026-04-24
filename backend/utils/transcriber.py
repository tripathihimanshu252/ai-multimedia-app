import whisper
from static_ffmpeg import add_paths # <--- Ye line add karein

# Ye line ffmpeg ko whisper ke liye active kar degi
add_paths() 

model = whisper.load_model("base")

def transcribe_media(file_path):
    # Print statement ko thoda highlight karte hain taaki terminal me dikhe
    print(f"\n🚀 [AI ENGINE] Starting transcription for: {file_path}")
    
    result = model.transcribe(file_path, verbose=False)
    
    print(f"✅ [AI ENGINE] Done processing {file_path}\n")
    
    return {
        "text": result['text'],
        "segments": result['segments']
    }