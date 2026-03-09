from fastapi import APIRouter
from pydantic import BaseModel

from agent.agent import process_user_request
from services.language_detection import detect_language

router = APIRouter()


class DebugRequest(BaseModel):
    text: str
    language: str | None = None


@router.post("/detect-language")
def detect_language_endpoint(payload: DebugRequest):
    text = payload.text or ""
    language = detect_language(text)
    return {
        "input_text": text,
        "language": language,
    }


@router.post("/debug")
def debug_response(payload: DebugRequest):
    text = payload.text or ""
    language = payload.language or detect_language(text)
    response_text = process_user_request(text, language)
    print(f"/debug input={text!r} language={language} response={response_text!r}")
    return {
        "input_text": text,
        "language": language,
        "response_text": response_text,
    }
