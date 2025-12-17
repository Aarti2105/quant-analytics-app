import asyncio
import json
import time
import websockets
from storage.db import insert_tick

SYMBOLS = ["btcusdt", "ethusdt"]

STREAM = "/".join([f"{s}@trade" for s in SYMBOLS])
URL = f"wss://stream.binance.com:9443/stream?streams={STREAM}"


async def stream_data():
    async with websockets.connect(URL) as ws:
        while True:
            msg = json.loads(await ws.recv())
            data = msg["data"]

            ts = int(time.time())
            symbol = data["s"]
            price = float(data["p"])
            qty = float(data["q"])

            insert_tick(ts, symbol, price, qty)
            print(symbol, price)


def start_ws():
    asyncio.run(stream_data())
