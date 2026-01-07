from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import asyncio

app = FastAPI()

clients = set()

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            await ws.receive_text()  # keep alive
    except:
        clients.remove(ws)

@app.post("/send_value")
async def send_value(data: dict):
    libor  = float(data["value"])
    fixing_date = data["fixing_date"]
    expiry_date  = data["expiry_date"]
    fei_ltp = data["fei_ltp"]
    eur_estr_3m_fixing = data["eur_estr_3m_fixing"]
    
    libor_based_price = 100 - libor
    contact_display_name = "FEIc1"
    LastTradePrice = fei_ltp
    diff = (libor_based_price - LastTradePrice)*100
    days_in_expiry = expiry_date - fixing_date
    per_day_chng = diff / days_in_expiry
    Spot_Lois = libor - (eur_estr_3m_fixing)*100

    # 🔢 COMPUTATION
    result = {
        "raw": value,
        "squared": value ** 2,
        "double": value * 2
    }

    # 🔥 PUSH to all connected browsers
    for ws in clients:
        await ws.send_json(result)

    return {"status": "sent"}
