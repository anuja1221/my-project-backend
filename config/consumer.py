import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        await self.accept()
        print("WebSocket Connected")

    async def receive(self, text_data=None, bytes_data=None):
        data = json.loads(text_data or "{}")
        message = data.get("message", "")
        await self.send(text_data = json.dumps({
            "message": f"{message}"
        }))

    async def disconnect(self, close_code):
        print("Connection closed")
