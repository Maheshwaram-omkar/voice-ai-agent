import io
import wave

try:
    from gtts import gTTS
except ModuleNotFoundError:
    gTTS = None


def _silent_wav_bytes(duration_seconds=0.5, sample_rate=16000):
    frames = int(duration_seconds * sample_rate)
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(b"\x00\x00" * frames)
    return buffer.getvalue()


def synthesize_speech(text, language):
    if not text:
        return _silent_wav_bytes()

    if gTTS is None:
        print("TTS unavailable: gTTS is not installed.")
        return _silent_wav_bytes()

    lang_map = {
        "English":"en",
        "Hindi":"hi",
        "Tamil":"ta"
    }

    tts = gTTS(text=text, lang=lang_map.get(language, "en"))

    audio = io.BytesIO()

    try:
        tts.write_to_fp(audio)
    except Exception as e:
        print(f"TTS synthesis failed: {e}")
        return _silent_wav_bytes()

    return audio.getvalue()
