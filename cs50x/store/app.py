from flask import Flask, render_template, request, session, redirect
from flask_session import Session
import sqlite3

app = Flask(__name__)

open = sqlite3.connect("store.db")
db = open.cursor()
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


@app.route("/")
def index():
    open = sqlite3.connect("store.db")
    open.row_factory = sqlite3.Row
    db = open.cursor()
    books = db.execute("SELECT * FROM store").fetchall()
    open.close()
    return render_template("books.html", books=books)

@app.route("/cart", methods=["GET", "POST"])
def cart():
    if "cart" not in session:
        session["cart"] = []
    if request.method == "POST":
        book_id = request.form.get("id")
        if book_id:
            session["cart"].append(book_id)
        return redirect("/cart")
    else:
        open = sqlite3.connect("store.db")
        open.row_factory = sqlite3.Row
        db = open.cursor()
        placeholders = ','.join(['?'] * len(session["cart"]))
        query = f"SELECT * FROM store WHERE id IN ({placeholders})"
        books = db.execute(query, session["cart"]).fetchall()
        open.close()
        return render_template("cart.html", books=books)

@app.route("/clear-cart", methods=["POST"])
def clear_cart():
    session.clear()
    return redirect("/cart")






