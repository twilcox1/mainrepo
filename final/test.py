import requests
import json
import csv
import os
import tkinter
from datetime import date

today = date.today()


CLIENT_ID = "pricecheck-bbc69fr5"
CLIENT_SECRET = "2-2EybzcCHULLA1I4R-xI9kr46zkzF83x_Ij7ykr"
TOKEN_URL = "https://api.kroger.com/v1/connect/oauth2/token"


def main():
    loc_check()
    while True:
        choice = input("What would you like to do? \n1. Update Location \n2. Track a new product \n3. Check price history \n4. Perform a price check \n5. Exit \n")
        if choice == "1":
            _ = get_loc()
            save_loc(_)
        elif choice == "2":
            _ = load_loc()
            new_item = (find_prod(_[1]))
            save_prod(new_item)
        elif choice == "3":
            print(load_prod())
        elif choice == "4":
            prod_list = load_prod()
            _ = load_loc()
            new_check = get_price(prod_list, _[1])
            new_csv(new_check)
        elif choice == "5":
            break

def get_loc():
    accesstoken = get_kroger_token()
    while True:
        location = input("what is your zip code? ")
        options = {}
        counter = 0
        url = f"https://api.kroger.com/v1/locations?filter.zipCode.near={location}&filter.limit=2&filter.radiusInMiles=100"
        headers = {
            "Authorization": f"Bearer {accesstoken}",
            "Content-Type": "application/json; charset=utf-8"
        }
        locations = requests.get(url, headers=headers)
        results = locations.json()
        checkerror = results.get("data")
        if checkerror:
            for result in results.get("data"):
                counter += 1
                addr = result["address"]
                address = f"{addr["addressLine1"]} {addr["city"]} {addr["state"]}"
                options[counter] = (address, result["locationId"])
                print(f"{counter} {address}")
            while True:
                try:
                    return options[int(input("which store #? "))]
                except:
                    continue
        elif not checkerror:
            print("Invalid zip code or there is not a kroger location within 100 miles")
            continue


def find_prod(location):
    accesstoken = get_kroger_token()
    while True:
        product = input("What item do you want to track? ")
        if len(product) <= 3 or len(product) >= 128:
            print("must have three or more characters and less than 128")
            continue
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
                counter += 1
                desc = prod["description"]
                prod_id = prod["productId"]
                options[counter] = (prod_id, desc)
                print(f"{counter} {desc}")
            while True:
                try:
                    return options[int(input("which item? "))]
                except:
                    print("Invalid choice. Please choose a valid option")
                    continue
        else:
            print("No results found. Please try again")
            continue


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
                        log_error(prod)
                        continue
            except:
                print("something went wrong")
        else:
            print("")


    return tracklist
        ##print(regular, promo, prodid)
        ##print(f"{counter} {prod["description"]} {price}")

##    print(json.dumps(prodz[], indent=2))

def new_csv(list):
    file_exists = os.path.isfile("price_history.csv")
    with open ("price_history.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["product_id", "description", "regular_price", "promo_price", "date"])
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

def save_loc(tup):
    with open("location_data.json", "w") as file:
        json.dump(tup, file, indent=2)

def load_loc():
    with open("location_data.json", "r") as file:
        return json.load(file)

def save_prod(prods):
    file_exists = os.path.isfile("product_list.csv")
    with open("product_list.csv", "a") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["product_id", "product_description"])
        writer.writerow(prods)

def load_prod():
    loaded_list = []
    file_exists = os.path.isfile("product_list.csv")
    if file_exists:
        with open("product_list.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                loaded_list.append(row["product_id"])
    else:
        print("no saved list of products exist. please create a new list.")
        return
    return loaded_list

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






main()

