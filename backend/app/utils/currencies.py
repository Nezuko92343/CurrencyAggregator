import pycountry

def code_to_iso4217(numeric_code: int) -> str:
    try:
        currency = pycountry.currencies.get(numeric=str(numeric_code))
        return currency.alpha_3 if currency else str(numeric_code)
    except Exception:
        return str(numeric_code)
