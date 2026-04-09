import requests
import sqlite3
import logging
from dataclasses import dataclass
from functools import wraps
from typing import List, Optional
import time

# ---------- LOGGING ----------
logging.basicConfig(level=logging.INFO)

# ---------- DATACLASS ----------
@dataclass
class User:
    id: int
    name: str
    email: str

# ---------- DECORATOR (RETRY) ----------
def retry(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for i in range(3):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logging.error(f"Error: {e}, retry {i+1}")
                time.sleep(1)
        raise Exception("Failed after retries")
    return wrapper

# ---------- API CLIENT ----------
class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    @retry
    def fetch_users(self) -> List[User]:
        res = requests.get(f"{self.base_url}/users")
        res.raise_for_status()
        data = res.json()

        return [User(id=u["id"], name=u["name"], email=u["email"]) for u in data]

# ---------- DATABASE ----------
class Database:
    def __init__(self, db_name: str = "users.db"):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row
        self.create_table()

    def create_table(self):
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT
        )
        """)

    def insert_user(self, user: User):
        try:
            self.conn.execute(
                "INSERT INTO users (id, name, email) VALUES (?, ?, ?)",
                (user.id, user.name, user.email)
            )
            self.conn.commit()
        except sqlite3.IntegrityError:
            logging.warning(f"User {user.id} already exists")

    def get_users(self):
        cursor = self.conn.execute("SELECT * FROM users")
        for row in cursor:
            yield dict(row)   # generator

# ---------- MAIN LOGIC ----------
def main():
    api = APIClient("https://jsonplaceholder.typicode.com")
    db = Database()

    users = api.fetch_users()

    for user in users:
        db.insert_user(user)

    print("Stored Users:")
    for u in db.get_users():
        print(u)

if __name__ == "__main__":
    main()