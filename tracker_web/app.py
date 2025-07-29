import os
from db import get_db, close_db
from flask import Flask, flash, redirect, render_template, request, session, jsonify
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
import sqlite3
from dothework import find_prod, get_loc, save_loc, save_prod, load_prod, remove_product, load_loc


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
        location = session["storeid"]
        input = request.get_json()
        print(input)
        results = find_prod(input, location)
        return jsonify(results)


@app.route("/save-store", methods=["POST"])
def save_store():
    if request.method == "POST":
        storeinfo = request.get_json()
        storeid, storeaddr = next(iter(storeinfo.items()))
        session["storeid"] = storeid
        print(storeinfo)
        save_loc(storeinfo)
        return jsonify({"status": "ok"})


@app.route("/save-product", methods=["POST"])
def save_product():
    location = session["storeid"]

    productinfo = request.get_json()
    save_prod(productinfo, location)
    return jsonify({"status": "ok"})


@app.route("/load-products", methods=["GET"])
def load_products():
    unique_stores, product_list = load_prod()
    return jsonify({
        "unique_stores": unique_stores,
        "product_list": product_list
    })


@app.route("/delete-product", methods=["POST"])
def delete_product():
    productinfo = request.get_json()
    remove_product(productinfo)
    return jsonify({"status": "ok"})


@app.route("get-locations")
def get_locations():
    stores = load_loc()
    return jsonify(stores)
