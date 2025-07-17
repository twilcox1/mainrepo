import os
from datab import get_db, close_db, get_purchase

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    purchases = get_purchase(session["user_id"])
    for row in purchases:
        print(dict(row["symbol"]))
    return render_template("index.html", purchases=purchases)

    return apology("TODO")


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    if request.method == "GET":
        return render_template("buy.html")
    else:
        quantity = request.form.get("shares")
        name = session.get("user_id")
        symbol = request.form.get("symbol")
        results = lookup(symbol)
        g = get_db()
        g.execute("INSERT OR IGNORE INTO stocks (symbol) VALUES (?)", (symbol.upper(),))
        stock = g.execute("SELECT id FROM stocks WHERE symbol = ?", (symbol,)).fetchone()
        stock_id = stock["id"]
        g.execute("INSERT INTO purchases (user_id, stock_id, quantity) VALUES (?, ?, ?)", (name, stock_id, quantity))
        g.commit()
        close_db()
        redirect('/')





    return apology("TODO")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    return apology("TODO")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    return render_template("quote.html")
    return apology("TODO")

@app.route("/quoted", methods=["POST"])
@login_required
def quoted():
    if request.method == "POST":
        g = get_db()

        symbol = request.form.get("symbol")
        results = lookup(symbol)
        name = str(results["name"])
        ticker = str(results["symbol"])
        price = str(results["price"])
        print(name + ticker + price)
        return render_template("quoted.html", name=name, ticker=ticker, price=price)
    else:
        return apology("omg")





@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")
    elif request.method == "POST":
        username = request.form.get("username")
        passhash = generate_password_hash(request.form.get("password"))
        cash = 10000
        conn = sqlite3.connect('finance.db')
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, hash, cash) VALUES (?, ?, ?)", (username, passhash, cash))
            conn.commit()
            return redirect('/login')
        except:
            return apology("username already in use")


@app.route('/debug')
@login_required
def debug():
    print(session)
    return str(session)




    ##return apology("TODO")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    return apology("TODO")
