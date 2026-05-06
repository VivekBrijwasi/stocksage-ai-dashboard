class ConnectionManager:
    def __init__(self):
        self.active_connections = {}

    async def connect(self, websocket, symbol):
        await websocket.accept()
        self.active_connections[symbol] = websocket

    async def send_price(self, symbol, price):
        ws = self.active_connections.get(symbol)
        if ws:
            await ws.send_json({"symbol": symbol, "price": price})