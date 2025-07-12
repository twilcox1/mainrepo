import requests
import sys
if len(sys.argv) == 1:
    sys.exit("Missing command-line argument")
elif len(sys.argv) == 2:
    a = sys.argv[1]
    try:
        a = float(a)
    except ValueError:
        sys.exit("Command-line argument is not a number.")


def main():
    if len(sys.argv) == 2:
        amount = sys.argv[1]
        try:
            response = requests.get('https://api.coincap.io/v2/assets/bitcoin')
        except requests.HTTPError:
            print("couldn't complete requests!")
            return
    content = response.json()
    price = float(content['data']['priceUsd'])
    price = price * float(amount)
    price = round(price, 4)
    print(f"${price:,.4f}")




main()
