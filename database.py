import sqlite3
import os

DB_PATH = "data/expense_teacker.db"

def get_connection():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   username TEXT UNIQUE,
                   password_hash TEXT,
                   salt TEXT)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS expenses (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id INTEGER,
                   date TEXT,
                   category TEXT,
                   amount REAL,
                   desription TEXT,
                   FOREIGN KEY(user_id) REFERENCES users(id))''')
    
    conn.commit()
    conn.close()