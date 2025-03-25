import requests
import sys

def main():
    if len(sys.argv) == 2:
        print("1")
        amount = sys.argv[1]
        try:
            response = requests.get('https://api.coincap.io/v2/assets/bitcoin')
        except requests.HTTPError:
            print("couldn't complete requests!")
            return
    content = response.json()
    price = content['data']
    prices = float(price.get('priceUsd'))
    prices = prices * float(amount)
    print(round(prices, 4))




main()
