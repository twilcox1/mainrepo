from flask import Flask, render_template, request, session, redirect, jsonify
from flask_session import Session
import sqlite3


conn = sqlite3.connect("shows.db")
cursor = conn.cursor()
cursor.execute("""
                CREATE TABLE IF NOT EXISTS shows (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
                )
                """)
conn.close()


app = Flask(__name__)

conn = sqlite3.connect("shows.db")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    q = request.args.get('q')
    if q:
        conn = sqlite3.connect("shows.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM shows WHERE title LIKE ?", ('%' + q + '%',))
        shows = cursor.fetchall()
        conn.close()
    else:
        shows = []
    return jsonify([dict(row) for row in shows])




