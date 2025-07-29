import requests
import json
import csv
import os
from datetime import date
from db import get_db, close_db

today = date.today()


CLIENT_ID = "pricecheck-bbc69fr5"
CLIENT_SECRET = "2-2EybzcCHULLA1I4R-xI9kr46zkzF83x_Ij7ykr"
TOKEN_URL = "https://api.kroger.com/v1/connect/oauth2/token"


def main():
    print("hi")


def get_loc(zip):
    options = []
    accesstoken = get_kroger_token()
    counter = 0
    url = f"https://api.kroger.com/v1/locations?filter.zipCode.near={zip}&filter.limit=2&filter.radiusInMiles=100"
    headers = {
        "Authorization": f"Bearer {accesstoken}",
        "Content-Type": "application/json; charset=utf-8"
    }
    locations = requests.get(url, headers=headers)
    results = locations.json()
    checkerror = results.get("data")
    if checkerror != None:
        for result in results.get("data"):
            counter += 1
            addr = result["address"]
            address = f"{addr["addressLine1"]} {addr["city"]} {addr["state"]}"
            options.append({f"{address}": f"{result["locationId"]}"})
    return options


def find_prod(product, location):
    accesstoken = get_kroger_token()
    options = []
    seen_ids = set()
    url = f"https://api.kroger.com/v1/products?filter.term={product}&filter.locationId={str(location)}&filter.limit=24"
    headers = {
        "Authorization": f"Bearer {accesstoken}",
        "Content-Type": "application/json; charset=utf-8"
    }
    prodlists = requests.get(url, headers=headers)
    prodz = prodlists.json()
    if prodz.get("data"):
        for prod in prodz['data']:
            desc = prod["description"]
            prod_id = prod["productId"]
            if prod_id not in seen_ids:
                options.append({"productid": prod_id, "productdesc": desc})
                seen_ids.add(prod_id)
            else:
                continue
    else:
        return options
    return options


def get_price(products, location):
    tracklist = {}
    accesstoken = get_kroger_token()
    for product in products:
        url = f"https://api.kroger.com/v1/products?filter.term={product}&filter.locationId={str(location)}"
        headers = {
            "Authorization": f"Bearer {accesstoken}",
            "Content-Type": "application/json; charset=utf-8"
        }
        prodlists = requests.get(url, headers=headers)
        prodz = prodlists.json()
        errorhandling = prodlists.status_code
        if errorhandling == 200:
            try:
                for prod in prodz['data']:
                    try:
                        price = prod['items'][0]['price']
                        regular = price['regular']
                        promo = price['promo']
                        prodid = prod['productId']
                        tracklist[prodid] = {
                            "description": prod["description"],
                            "regular price": regular,
                            "promo price": promo,
                        }
                    except:
                        continue
            except:
                return "error"
        else:
            return "error"

    return tracklist


def new_csv(list):
    ...


def get_kroger_token():
    data = {
        "grant_type": "client_credentials",
        "scope": "product.compact"
    }

    response = requests.post(
        TOKEN_URL,
        data=data,
        auth=(CLIENT_ID, CLIENT_SECRET),
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )

    token_data = response.json()
    return token_data.get("access_token")


def save_loc(x):
    storeid, storeaddr = next(iter(x.items()))
    storeid = storeid
    db = get_db()
    db.execute(
        "INSERT OR IGNORE INTO stores (store_id, address) VALUES (?, ?)", (storeid, storeaddr))
    db.commit()
    db.close()


def load_loc():
    stores = []
    db = get_db()
    cur = db.execute("SELECT * FROM stores")
    rows = cur.fetchall()
    if rows:
        for row in rows:
        store_id = row["store_id"]
        address = row["address"]
        stores.append({"store_id": store_id, "address": address})
    return stores


def save_prod(prods, location):
    productid = prods["productid"]
    productdesc = prods["productdesc"]

    db = get_db()
    cur = db.execute(
        "SELECT 1 FROM products WHERE product_id = ? AND store_id = ?", (productid, location))
    exists = cur.fetchone()
    if not exists:
        db.execute(
            "INSERT INTO products (product_id, description, store_id) VALUES (?, ?, ?)", (
                productid, productdesc, location)
        )
        db.commit()
        db.close()


def load_prod():
    unique_stores = []
    productlist = []
    db = get_db()
    stores = db.execute("SELECT * FROM stores")
    for store in stores:
        id = store["store_id"]
        address = store["address"]
        unique_stores.append({"store_id": id, "address": address})
    products = db.execute("SELECT * FROM products")
    for product in products:
        product_id = product["product_id"]
        product_desc = product["description"]
        store_id = product["store_id"]
        productlist.append(
            {"product_id": product_id, "product_desc": product_desc, "store_id": store_id})
    db.close()
    return unique_stores, productlist


def log_error(err):
    with open("error_handling.csv", "a") as file:
        writer = csv.writer(file)
        writer.writerow([err["productId"], err["description"]])


def loc_check():
    file_check = os.path.isfile("location_data.json")
    if not file_check:
        _ = get_loc()
        save_loc(_)
    elif file_check:
        accesstoken = get_kroger_token()
        check = load_loc()
        headers = {
            "Authorization": f"Bearer {accesstoken}",
            "Content-Type": "application/json; charset=utf-8"
        }
        try:
            url = f"https://api.kroger.com/v1/locations/{check[1]}"
            cl = requests.get(url, headers=headers)
        except:
            print("location data corrupt. Recapturing your location...")
            _ = get_loc()
            save_loc(_)
            return
        if cl.status_code != 200:
            print("Location data corrupt. Recapturing your location...")
            idk = get_loc()
            save_loc(idk)
        else:
            return


def open_csv():
    file_exist = os.path.isfile("price_history.csv")
    if file_exist:
        with open("price_history.csv", "r") as file:
            os.startfile("price_history.csv")
    else:
        return


def remove_product(product):
    productid = product["productid"]
    storeid = product["storeid"]
    db = get_db()
    db.execute(
        "DELETE FROM products WHERE product_id = ? AND store_id = ?", (productid, storeid))
    db.commit()
    db.close()


if __name__ == "__main__":
    main()
