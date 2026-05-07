import psycopg2

conn = psycopg2.connect(
    database="fastapi_db",
    user="postgres",
    password="12345678",
    host="localhost",
    port="5432"
)

print("Connected!")