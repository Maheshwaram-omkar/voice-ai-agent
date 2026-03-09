from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import time

from services.speech_to_text import transcribe_audio
from services.language_detection import detect_language
from agent.agent import process_user_request
from services.text_to_speech import synthesize_speech

router = APIRouter()

@router.websocket("/voice")
async def voice_agent(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            audio_bytes = await websocket.receive_bytes()
            start = time.time()

            try:
                text = transcribe_audio(audio_bytes)
                lang = detect_language(text)
                response_text = process_user_request(text, lang)
                print(f"/voice text={text!r} language={lang} response={response_text!r}")
                audio_response = synthesize_speech(response_text, lang)
            except Exception as e:
                print(f"Voice pipeline error: {e}")
                audio_response = synthesize_speech(
                    "Sorry, I could not process your request.",
                    "English",
                )

            latency = time.time() - start
            print("Latency:", latency)
            await websocket.send_bytes(audio_response)
    except WebSocketDisconnect:
        print("Client disconnected from /voice websocket.")
