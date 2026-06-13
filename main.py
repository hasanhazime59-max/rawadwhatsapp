from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from chat import manager

app = FastAPI()

@app.get("/chat")
def home():
    return FileResponse("test_chat.html")

@app.websocket("/ws/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    await manager.connect(username, websocket)

    try:
        while True:
            data = await websocket.receive_text()

            receiver, message = data.split("|", 1)
            await manager.send_private(username, receiver, message)

    except:
        manager.disconnect(username)