from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg2://postgres:1234@localhost:5432/FastAuth"


engine = create_engine(DATABASE_URL)
connection = engine.connect()
print("Подключение успешно!")
connection.close()