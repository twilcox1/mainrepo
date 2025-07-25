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
    # loc_check()
    # while True:
    #     choice = input(
    #         "What would you like to do? \n1. Update Location \n2. Track a new product \n3. Check price history \n4. Perform a price check \n5. Exit \n")
    #     if choice == "1":
    #         _ = get_loc()
    #         save_loc(_)
    #     elif choice == "2":
    #         _ = load_loc()
    #         new_item = (find_prod(_[1]))
    #         save_prod(new_item)
    #     elif choice == "3":
    #         print(load_prod())
    #     elif choice == "4":
    #         prod_list = load_prod()
    #         _ = load_loc()
    #         new_check = get_price(prod_list, _[1])
    #         new_csv(new_check)
    #     elif choice == "5":
    #         break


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
    # options[address] = result["locationId"]
    # if options != []:
    #     print(options)
    #     return options
    # else:
    #     options.append({"error": "error"})
    #     return options

    #     while True:
    #         try:
    #             return options[int(input("which store #? "))]
    #         except:
    #             continue
    # elif not checkerror:
    #     print("Invalid zip code or there is not a kroger location within 100 miles")
    #     continue


def find_prod(product, location):
    accesstoken = get_kroger_token()
    options = {}
    counter = 0
    url = f"https://api.kroger.com/v1/products?filter.term={product}&filter.locationId={str(location)}"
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
            if desc not in options.values() and prod_id not in options.values():
                options["productid"] = prod_id
                options["productdesc"] = desc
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
    # print(regular, promo, prodid)
    # print(f"{counter} {prod["description"]} {price}")

# print(json.dumps(prodz[], indent=2))


def new_csv(list):
    file_exists = os.path.isfile("price_history.csv")
    with open("price_history.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
                                "product_id", "description", "regular_price", "promo_price", "date"])
        if not file_exists:
            writer.writeheader()
        for prod_id, info in list.items():
            row = {
                "product_id": prod_id,
                "description": info["description"],
                "regular_price": info["regular price"],
                "promo_price": info["promo price"],
                "date": today,
            }
            writer.writerow(row)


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
    storeid = int(storeid)
    db = get_db()
    db.execute(
        "INSERT OR IGNORE INTO stores (store_number, address) VALUES (?, ?)", (storeid, storeaddr))
    db.commit()
    db.close()


def load_loc():
    file_exists = os.path.isfile("location_data.json")
    if file_exists:
        with open("location_data.json", "r") as file:
            return json.load(file)
    else:
        return "error"


def save_prod(prods):
    print(prods)
    file_exists = os.path.isfile("product_list.csv")
    with open("product_list.csv", "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["product_id", "product_description"])
        for product_id, description in prods.items():
            writer.writerow([product_id, description])


def load_prod():
    id_list = []
    desc_list = []
    file_exists = os.path.isfile("product_list.csv")
    if file_exists:
        with open("product_list.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                id_list.append(row["product_id"])
                desc_list.append(row["product_description"])
    else:
        return
    return id_list, desc_list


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


if __name__ == "__main__":
    main()
