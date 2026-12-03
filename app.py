from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path(__file__).with_name("waste_food.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS donations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                donor_name TEXT NOT NULL,
                food_name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                location TEXT NOT NULL,
                expiry_time TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Available',
                created_at TEXT NOT NULL
            )
        """)

@app.route("/")
def index():
    with get_db() as conn:
        donations = conn.execute(
            "SELECT * FROM donations ORDER BY id DESC"
        ).fetchall()
        total = conn.execute("SELECT COUNT(*) FROM donations").fetchone()[0]
        available = conn.execute(
            "SELECT COUNT(*) FROM donations WHERE status='Available'"
        ).fetchone()[0]
        claimed = conn.execute(
            "SELECT COUNT(*) FROM donations WHERE status='Claimed'"
        ).fetchone()[0]
    return render_template("index.html", donations=donations,
                           total=total, available=available, claimed=claimed)

@app.route("/add", methods=["POST"])
def add_donation():
    donor = request.form.get("donor_name", "").strip()
    food = request.form.get("food_name", "").strip()
    quantity = request.form.get("quantity", "").strip()
    location = request.form.get("location", "").strip()
    expiry = request.form.get("expiry_time", "").strip()

    if not all([donor, food, quantity, location, expiry]):
        flash("Please complete all fields.", "error")
        return redirect(url_for("index"))
    try:
        quantity = int(quantity)
        if quantity <= 0:
            raise ValueError
    except ValueError:
        flash("Quantity must be a positive whole number.", "error")
        return redirect(url_for("index"))

    with get_db() as conn:
        conn.execute("""
            INSERT INTO donations
            (donor_name, food_name, quantity, location, expiry_time, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (donor, food, quantity, location, expiry,
              datetime.now().strftime("%Y-%m-%d %H:%M")))
    flash("Food donation added successfully.", "success")
    return redirect(url_for("index"))

@app.route("/claim/<int:donation_id>", methods=["POST"])
def claim_donation(donation_id):
    with get_db() as conn:
        cur = conn.execute("""
            UPDATE donations SET status='Claimed'
            WHERE id=? AND status='Available'
        """, (donation_id,))
    if cur.rowcount:
        flash("Donation claimed. Please contact the donor and arrange safe collection.", "success")
    else:
        flash("This donation is no longer available.", "error")
    return redirect(url_for("index"))

@app.route("/delete/<int:donation_id>", methods=["POST"])
def delete_donation(donation_id):
    with get_db() as conn:
        conn.execute("DELETE FROM donations WHERE id=?", (donation_id,))
    flash("Donation listing deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
