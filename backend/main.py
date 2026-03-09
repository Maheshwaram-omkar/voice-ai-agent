from fastapi import FastAPI

from backend.debug import router as debug_router
from backend.site import router as site_router
from backend.websocket import router

app = FastAPI(title="Voice AI Agent")
app.include_router(router)
app.include_router(debug_router)
app.include_router(site_router)

@app.get("/health")
def health():
    return {"status": "running"}
