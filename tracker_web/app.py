import os
from db import get_db, close_db
from flask import Flask, flash, redirect, render_template, request, session, jsonify
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3
from dothework import find_prod, get_loc, save_loc


app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


@app.after_request
def after_request(response):
    response.headers["Cache-Control"] = "no-cache, no store, must revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
def index():
    if request.method == "GET":
        return render_template("index.html")
    else:
        return render_template("error.html")


@app.route("/location", methods=["POST"])
def location():
    if request.method == "POST":
        zip_entry = request.get_json()
        a = get_loc(zip_entry)
        return jsonify(a)


@app.route("/productlist", methods=["POST"])
def productlist():
    if request.method == "POST":
        input = request.get_json()
        print(input)
        for each in input
        results = find_prod(input, "62000032")
        return jsonify(results)


@app.route("/save-store", methods=["POST"])
def save_store():
    if request.method == "POST":
        storeinfo = request.get_json()
        print(storeinfo)
        save_loc(storeinfo)
        return jsonify({"status": "ok"})
