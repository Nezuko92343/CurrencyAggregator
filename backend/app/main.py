import os
import aiohttp
import pycountry
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Currency Aggregator API")

# 🔹 Шлях до фронтенду (frontend знаходиться поруч з backend)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.dirname(BASE_DIR)
FRONTEND_DIR = os.path.join(PROJECT_DIR, "frontend")

if not os.path.exists(FRONTEND_DIR):
    raise RuntimeError(f"Frontend folder {FRONTEND_DIR} does not exist")

# 🔹 Підключаємо статичні файли (CSS, JS)
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/", response_class=FileResponse)
async def index():
    """Повертає головну HTML-сторінку"""
    return os.path.join(FRONTEND_DIR, "index.html")


# 🔹 Отримуємо повну назву валюти по ISO-коду (наприклад 840 → USD → US Dollar)
def get_currency_name(code: int) -> str:
    try:
        currency = pycountry.currencies.get(numeric=f"{code:03d}")
        if currency:
            return currency.alpha_3  # Повертаємо тільки код валюти
        else:
            return str(code)
    except Exception:
        return str(code)


@app.get("/v1/rates/monobank")
async def get_monobank_rates():
    """Отримує всі курси валют із Monobank API"""
    url = "https://api.monobank.ua/bank/currency"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                return {"error": "Не вдалося отримати курси валют"}
            data = await resp.json()

    result = []
    for item in data:
        code_a = item.get("currencyCodeA")
        code_b = item.get("currencyCodeB")
        if code_a and code_b:
            result.append({
                "ccy": get_currency_name(code_a),
                "base_ccy": get_currency_name(code_b),
                "buy": item.get("rateBuy", item.get("rateCross")),
                "sale": item.get("rateSell", item.get("rateCross")),
                "bank": "Monobank" 
            })
    return result
