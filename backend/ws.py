### backend/ws.py
from fastapi import APIRouter, WebSocket
import json

router = APIRouter()


@router.websocket("/realtime")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Received: {data}")
