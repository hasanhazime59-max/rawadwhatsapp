from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active = {}

    async def connect(self, username, websocket):
        await websocket.accept()
        self.active[username] = websocket

    def disconnect(self, username):
        self.active.pop(username, None)

    async def send_private(self, sender, receiver, message):
        if receiver in self.active:
            await self.active[receiver].send_text(f"{sender}|{message}")

manager = ConnectionManager()