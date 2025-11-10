import os
import aiohttp
import asyncio
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Currency Aggregator API")

# Папка фронтенду
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # backend/
PROJECT_DIR = os.path.dirname(BASE_DIR)
FRONTEND_DIR = os.path.join(PROJECT_DIR, "frontend")

if not os.path.exists(FRONTEND_DIR):
    raise RuntimeError(f"Frontend folder {FRONTEND_DIR} does not exist")

# Статика
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

@app.get("/", response_class=FileResponse)
async def index():
    return os.path.join(FRONTEND_DIR, "index.html")


# Ендпоінт Monobank
@app.get("/v1/rates/monobank")
async def get_monobank_rates():
    url = "https://api.monobank.ua/bank/currency"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                return {"error": "Не вдалося отримати курси"}
            data = await resp.json()

    # Фільтруємо USD і EUR
    result = []
    for item in data:
        if item.get("currencyCodeA") in [840, 978]:  # USD=840, EUR=978
            result.append({
                "ccy": "USD" if item["currencyCodeA"] == 840 else "EUR",
                "base_ccy": "UAH",
                "buy": item.get("rateBuy", item.get("rateCross")),
                "sale": item.get("rateSell", item.get("rateCross"))
            })
    return result
