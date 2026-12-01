from sqlalchemy import text
from app.database import engine

try: 
    with engine.connect() as connection:
        result = connection.execute(text("Select current_database()"))
        print("Connected to:", result.scalar())
        print("Database connection successful!")

except Exception as error:
    print("Database conneciton failed:")
    print(error)