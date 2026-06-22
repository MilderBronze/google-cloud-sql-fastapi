from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

url = URL.create(
    drivername="postgresql+psycopg",
    username="app_user",
    password="Sumit@123",
    host="34.100.201.146",
    port=5432,
    database="app_db",
)

engine = create_engine(url)  # yaha pe dns lookup, tcp connection, authentication happens
engine2=create_engine(url)
with engine.connect() as conn:
    print("Connected")
    result = conn.execute(text("SELECT * FROM users"))

    for row in result:
        print(row)
print("done")