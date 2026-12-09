import sqlite3

def create_database():
    conn = sqlite3.connect("business.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def add_transaction(transaction_type, amount, description, date):
    conn = sqlite3.connect("business.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions (type, amount, description, date)
        VALUES (?, ?, ?, ?)
    """, (transaction_type, amount, description, date))

    conn.commit()
    conn.close()
