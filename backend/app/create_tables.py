from database import engine, Base
from models.currency_model import Currency


Base.metadata.create_all(bind=engine)
print("Таблиці створено!")
