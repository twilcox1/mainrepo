from flask import Flask, render_template, request
import sqlite3


app = Flask(__name__)

SPORTS = [
    "basketball",
    "soccer",
    "ultimate frisby",
]

@app.route("/")
def index():
    return render_template("index.html", sports=SPORTS)

@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name")
    if not name:
        return render_template("error.html", message="Missing Name")
    sport = request.form.get("sport")
    if not sport:
        return render_template("error.html", message="Missing Sport")
    if sport not in SPORTS:
        return render_template("error.html", message="Invalid Sport")
    open = sqlite3.connect("registrants.db")
    open.execute("""
                CREATE TABLE IF NOT EXISTS registrants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                sport TEXT NOT NULL
                );
                """)
    db = open.cursor()
    db.execute("INSERT INTO registrants ('name', 'sport') VALUES(?, ?)", (name, sport))
    open.commit()
    return render_template("success.html")

@app.route("/registrants")
def registrants():
    open = sqlite3.connect("registrants.db")
    open.row_factory = sqlite3.Row
    db = open.cursor()
    db.execute("SELECT name, sport FROM registrants")
    registrants = db.fetchall()
    open.close()
    return render_template("registrants.html", registrants=registrants)





    ##if not request.form.get("name") or request.form.get("sport") not in SPORTS:
        ##return render_template("failure.html")
    ##return render_template("success.html")
