from flask import Flask, render_template, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
import requests

app = Flask(__name__)
app.secret_key = "quote-generator-local-demo"
DATABASE = Path(__file__).with_name("quotes.db")
QUOTE_API_URL = "https://dummyjson.com/quotes/random"

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS quote_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quote TEXT NOT NULL,
                author TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def fetch_random_quote():
    response = requests.get(QUOTE_API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    quote = data.get("quote", "").strip()
    author = data.get("author", "").strip()

    if not quote or not author:
        raise ValueError("The quote service returned incomplete information.")

    return quote, author

@app.route("/")
def index():
    with get_connection() as connection:
        history = connection.execute(
            "SELECT id, quote, author, created_at FROM quote_history ORDER BY id DESC LIMIT 20"
        ).fetchall()
    return render_template("index.html", history=history)

@app.route("/new-quote", methods=["POST"])
def new_quote():
    try:
        quote, author = fetch_random_quote()
        created_at = datetime.now(timezone.utc).astimezone().strftime("%d %b %Y, %I:%M %p")
        with get_connection() as connection:
            connection.execute(
                "INSERT INTO quote_history (quote, author, created_at) VALUES (?, ?, ?)",
                (quote, author, created_at)
            )
        flash("A new quote has been added to your history.", "success")
    except (requests.RequestException, ValueError) as error:
        app.logger.warning("Quote API request failed: %s", error)
        flash("Could not fetch a quote right now. Please check your internet connection and try again.", "error")

    return redirect(url_for("index"))

@app.route("/clear-history", methods=["POST"])
def clear_history():
    with get_connection() as connection:
        connection.execute("DELETE FROM quote_history")
    flash("Quote history has been cleared.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
