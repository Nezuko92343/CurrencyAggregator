from app.database import Base, engine
from app.models.currency_model import Currency
from app.models.institution_model import Institution
from app.models.user_model import User  # якщо потрібно

# Створення таблиць у базі
Base.metadata.create_all(bind=engine)
print("Таблиці створені!")
