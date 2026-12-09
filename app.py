
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("business.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db()
    conn.execute("""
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

@app.route("/")
def home():
    conn = get_db()

    income = conn.execute(
        "SELECT SUM(amount) FROM transactions WHERE type='Income'"
    ).fetchone()[0] or 0

    expense = conn.execute(
        "SELECT SUM(amount) FROM transactions WHERE type='Expense'"
    ).fetchone()[0] or 0

    records = conn.execute(
        "SELECT * FROM transactions ORDER BY id DESC"
    ).fetchall()

    conn.close()

    profit = income - expense

    return render_template(
        "index.html",
        income=income,
        expense=expense,
        profit=profit,
        records=records
    )

@app.route("/add", methods=["POST"])
def add_transaction():
    transaction_type = request.form["type"]
    amount = float(request.form["amount"])
    description = request.form["description"]
    date = request.form["date"]

    conn = get_db()
    conn.execute(
        "INSERT INTO transactions (type, amount, description, date) VALUES (?, ?, ?, ?)",
        (transaction_type, amount, description, date)
    )
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
