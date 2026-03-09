from langdetect import detect

def detect_language(text):
    if not text or not text.strip():
        return "English"

    try:
        lang = detect(text)
    except Exception:
        return "English"

    if lang == "hi":
        return "Hindi"

    if lang == "ta":
        return "Tamil"

    return "English"
