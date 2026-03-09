import tempfile
import os

try:
    import whisper
except Exception:
    whisper = None

model = None


def transcribe_audio(audio_bytes):
    global model

    if not audio_bytes:
        return ""

    if whisper is None:
        print("STT unavailable: whisper import failed in this environment.")
        return ""

    if model is None:
        try:
            model = whisper.load_model("base")
        except Exception as e:
            print(f"STT model load failed: {e}")
            return ""

    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(audio_bytes)
        path = f.name

    try:
        result = model.transcribe(path)
    except Exception as e:
        print(f"STT transcription failed: {e}")
        return ""
    finally:
        try:
            os.remove(path)
        except OSError:
            pass

    return result["text"]
