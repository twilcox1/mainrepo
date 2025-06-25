import requests


id = "pricecheck-bbc69fr5"
secret = "2-2EybzcCHULLA1I4R-xI9kr46zkzF83x_Ij7ykr"
baseurl = "https://api.kroger.com"
redirect = "http://localhost:3000/callback"

def main():
    location = input("what is your zip code? ")
    item = input("what item would you like to price check? ")
    get_price(item)
    get_location(location)

def get_price(items):
    ...
def get_location(zip):
    ...




