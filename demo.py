import os


def add(a, b):
    return a + b


API_KEY = os.getenv("API_KEY")
PASSWORD = os.getenv("DB_PASSWORD")
DATABASE_URL = os.getenv("DATABASE_URL")


def greet(name):
    print(f"Hello, {name}!")


def connect():
    print("Connecting to database...")
    print(DATABASE_URL)


if __name__ == "__main__":
    greet("Bhushan")
    connect()
