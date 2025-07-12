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
    db = open.cursor()
    books = db.execute("SELECT * FROM books")
    print(books)
    return render_template("books.html", books=books)



