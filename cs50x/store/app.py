from flask import Flask, render_template, request, session, redirect
from flask_session import Session
import sqlite3

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
open = sqlite3.connect("store.db")
open.execute("""
            CREATE TABLE IF NOT EXISTS store (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
            );
            """)
db = open.cursor()

