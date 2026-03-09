from agent.prompts import AGENT_PROMPT
from agent.tools import book_appointment, cancel_appointment
from services.language_detection import detect_language
from openai import OpenAI
import json
import os
import re

client = None


def _get_client():
    global client

    if client is not None:
        return client

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("LLM unavailable: OPENAI_API_KEY is not set.")
        return None

    try:
        client = OpenAI(api_key=api_key)
    except Exception as e:
        print(f"LLM client init failed: {e}")
        return None

    return client


def _fallback_intent(user_text):
    text = (user_text or "").strip()
    lower = text.lower()

    if not text:
        return "Please say what you want to do, for example: book appointment with Dr. Rao tomorrow at 10 AM."

    if "cancel" in lower:
        return cancel_appointment({})

    if any(word in lower for word in ["book", "appointment", "schedule"]):
        doctor_match = re.search(r"(dr\.?\s+[a-zA-Z]+)", text, re.IGNORECASE)
        time_match = re.search(r"\b(\d{1,2}(:\d{2})?\s*(am|pm)?)\b", lower)
        date_match = re.search(
            r"\b(today|tomorrow|\d{1,2}[/-]\d{1,2}([/-]\d{2,4})?)\b",
            lower,
        )

        data = {
            "doctor": doctor_match.group(1) if doctor_match else "General Physician",
            "date": date_match.group(1) if date_match else "next available day",
            "time": time_match.group(1) if time_match else "next available slot",
        }
        return book_appointment(data)

    return "I can help with booking or cancelling appointments. Please provide doctor, date, and time."


def process_user_request(user_text, language=None):
    language = language or detect_language(user_text or "")

    llm_client = _get_client()
    if llm_client is None:
        return _fallback_intent(user_text)

    prompt = AGENT_PROMPT.format(user_input=user_text, language=language)
    try:
        response = llm_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content":prompt}]
        )
        result = response.choices[0].message.content or ""
    except Exception as e:
        print(f"LLM request failed: {e}")
        return _fallback_intent(user_text)

    try:
        data = json.loads(result)

        if data["intent"] == "book":
            return book_appointment(data)

        if data["intent"] == "cancel":
            return cancel_appointment(data)

    except Exception:
        return _fallback_intent(user_text)

    return result or _fallback_intent(user_text)
