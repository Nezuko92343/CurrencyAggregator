import requests
from datetime import datetime
from typing import List, Dict

# CurrencyService відповідає за отримання курсів валют і конвертацію
class CurrencyService:
    def __init__(self, api_url: str):
        self.api_url = api_url
        self.cache: Dict[str, Dict] = {}  # кеш курсів валют

    def fetch_currencies(self) -> List[Dict]:
        """
        Отримуємо курси валют з API банку.
        Використовуємо кеш, якщо дані вже були отримані сьогодні.
        """
        today_str = datetime.now().strftime("%Y-%m-%d")
        if today_str in self.cache:
            # Повертаємо кешовані дані
            return self.cache[today_str]

        try:
            response = requests.get(self.api_url)
            response.raise_for_status()
            data = response.json()  # очікуємо JSON від банку
            # кешуємо на сьогодні
            self.cache[today_str] = data
            return data
        except requests.RequestException as e:
            print("Помилка при отриманні даних з API:", e)
            # Якщо немає даних з API – повертаємо порожній список
            return []

    def get_currency_by_code(self, code: str) -> Dict:
        """
        Отримуємо інформацію про конкретну валюту за кодом.
        """
        currencies = self.fetch_currencies()
        for currency in currencies:
            if currency.get("ccy") == code.upper():
                return currency
        return {}

    def convert(self, amount: float, from_code: str, to_code: str) -> float:
        """
        Конвертуємо суму з однієї валюти в іншу.
        """
        from_currency = self.get_currency_by_code(from_code)
        to_currency = self.get_currency_by_code(to_code)

        if not from_currency or not to_currency:
            raise ValueError("Валюта не знайдена")
        
        from_rate = float(from_currency["buy"])  # або "sale" залежно від логіки 
        to_rate = float(to_currency["buy"])
        
        # Конвертуємо через базову валюту (наприклад, гривня)
        base_amount = amount * from_rate
        converted_amount = base_amount / to_rate
        return round(converted_amount, 2)

if __name__ == "__main__":
    API_URL = "https://api.privatbank.ua/p24api/pubinfo?exchange&coursid=11"
    service = CurrencyService(API_URL)

    # Отримати всі валюти
    all_currencies = service.fetch_currencies()
    print("Всі валюти:", all_currencies)

    # Отримати інформацію про USD
    usd_info = service.get_currency_by_code("USD")
    print("Інформація про USD:", usd_info)

    # Конвертувати 100 USD в EUR
    converted = service.convert(100, "USD", "EUR")
    print("100 USD у EUR =", converted)
