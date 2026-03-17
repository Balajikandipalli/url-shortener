"""
app.py — URL Shortener web app
Run with: python app.py
Then open: http://localhost:5000
"""

import sqlite3
import random
import string
from flask import Flask, request, redirect, render_template, url_for

# Create the Flask app
app = Flask(__name__)

# ── Database setup ────────────────────────────────────────────────────────────

def get_db():
    """Connect to the SQLite database (creates it if it doesn't exist)."""
    conn = sqlite3.connect("urls.db")
    conn.row_factory = sqlite3.Row  # lets us access columns by name
    return conn


def init_db():
    """Create the urls table if it doesn't already exist."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            original  TEXT    NOT NULL,
            short     TEXT    NOT NULL UNIQUE,
            clicks    INTEGER NOT NULL DEFAULT 0,
            created   TEXT    NOT NULL DEFAULT (datetime('now'))
        )
    """)
    conn.commit()
    conn.close()


# ── Helper functions ──────────────────────────────────────────────────────────

def make_short_code(length=6):
    """Generate a random 6-character code like 'aB3xZ9'."""
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))


def shorten_url(original_url):
    """
    Save the URL to the database and return its short code.
    If the URL was already shortened before, return the existing code.
    """
    conn = get_db()

    # Check if this URL already has a short code
    existing = conn.execute(
        "SELECT short FROM urls WHERE original = ?", (original_url,)
    ).fetchone()

    if existing:
        conn.close()
        return existing["short"]

    # Generate a unique short code
    while True:
        code = make_short_code()
        clash = conn.execute(
            "SELECT id FROM urls WHERE short = ?", (code,)
        ).fetchone()
        if not clash:
            break  # code is unique, stop generating

    conn.execute(
        "INSERT INTO urls (original, short) VALUES (?, ?)",
        (original_url, code)
    )
    conn.commit()
    conn.close()
    return code


def get_all_urls():
    """Return all shortened URLs, newest first."""
    conn = get_db()
    rows = conn.execute(
        "SELECT original, short, clicks, created FROM urls ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return rows


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/", methods=["GET", "POST"])
def index():
    """Home page — shows the form and the list of all shortened URLs."""
    short_url = None
    error = None

    if request.method == "POST":
        original = request.form.get("url", "").strip()

        # Basic validation
        if not original:
            error = "Please enter a URL."
        elif not original.startswith(("http://", "https://")):
            error = "URL must start with http:// or https://"
        else:
            code = shorten_url(original)
            short_url = request.host_url + code  # e.g. http://localhost:5000/aB3xZ9

    urls = get_all_urls()
    return render_template("index.html", short_url=short_url, error=error, urls=urls)


@app.route("/<code>")
def redirect_to_url(code):
    """When someone visits a short link, redirect them to the original URL."""
    conn = get_db()
    row = conn.execute(
        "SELECT original FROM urls WHERE short = ?", (code,)
    ).fetchone()

    if not row:
        conn.close()
        return render_template("404.html"), 404

    # Increment the click counter
    conn.execute("UPDATE urls SET clicks = clicks + 1 WHERE short = ?", (code,))
    conn.commit()
    conn.close()

    return redirect(row["original"])


# ── Start the app ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()           # create the database table on startup
    app.run(debug=True) # debug=True auto-reloads when you save changes
