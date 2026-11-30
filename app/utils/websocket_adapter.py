from fastapi import WebSocket
class WebSocketManager:
    def __init__(self) -> None:
        self.clients = []
        self.broadcast_message = 0

    def add_client(self,ws):
        self.clients.append(ws)
    def kick_client(self,ws):
        self.clients.remove(ws)
    async def broadcast(self,data):
        for client in self.clients:
            await client.send_json(data)


ws_manager = WebSocketManager()
