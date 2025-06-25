import requests
import json
import csv

CLIENT_ID = "pricecheck-bbc69fr5"
CLIENT_SECRET = "2-2EybzcCHULLA1I4R-xI9kr46zkzF83x_Ij7ykr"
TOKEN_URL = "https://api.kroger.com/v1/connect/oauth2/token"


def main():
    while True:
        choice = input("What would you like to do? \n 1. Update Location \n 2. Check price of an item \n 3. Check price history")
        if choice == "1":
            idk = get_loc()
            with open ("saved_data.txt", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(idk[0])
                writer.writerow(idk[1])




##def main():
##    loc = input("what is your zip? ")
##    prod = input("what product? ")
##    home = get_loc(loc)
##    print(home[1])
##    new_csv(get_price(prod, home[1]))

def get_loc():
    location = input("what is your zip code? ")
    options = {}
    counter = 0
    global accesstoken
    accesstoken = get_kroger_token()
    url = f"https://api.kroger.com/v1/locations?filter.zipCode.near={location}&filter.limit=2"
    headers = {
        "Authorization": f"Bearer {accesstoken}",
        "Content-Type": "application/json; charset=utf-8"
    }
    locations = requests.get(url, headers=headers)
    results = locations.json()
    for result in results["data"]:
        counter += 1
        addr = result["address"]
        address = f"{addr["addressLine1"]} {addr["city"]} {addr["state"]}"
        options[counter] = (address, result["locationId"])
        print(f"{counter} {address}")
    return options[int(input("which store #? "))]

def get_price(product, location):
    tracklist = {}
    counter = 0
    url = f"https://api.kroger.com/v1/products?filter.term={product}&filter.locationId={str(location)}"
    headers = {
        "Authorization": f"Bearer {accesstoken}",
        "Content-Type": "application/json; charset=utf-8"
    }
    prodlists = requests.get(url, headers=headers)
    prodz = prodlists.json()
    for prod in prodz['data']:
        counter += 1
        price = prod['items'][0]['price']
        regular = price['regular']
        promo = price['promo']
        prodid = prod['productId']
        tracklist[prodid] = {
            "description": prod["description"],
            "regular price": regular,
            "promo price": promo,
        }
    print(tracklist)
    return tracklist
        ##print(regular, promo, prodid)
        ##print(f"{counter} {prod["description"]} {price}")

##    print(json.dumps(prodz[], indent=2))

def new_csv(list):
    with open ("newfile2.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["product_id", "description", "regular_price", "promo_price"])
        if file.tell() == 0:
            writer.writeheader()
        for prod_id, info in list.items():
            row = {
                "product_id": prod_id,
                "description": info["description"],
                "regular_price": info["regular price"],
                "promo_price": info["promo price"]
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

main()

