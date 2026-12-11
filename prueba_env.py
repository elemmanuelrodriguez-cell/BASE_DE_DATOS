import os
from dotenv import load_dotenv



load_dotenv()


host = os.getenv("DB_HOST")
port = int(os.getenv("DB_PORT", 61001))
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
database = os.getenv("DB_NAME")

print(host, port, user, password, database)
