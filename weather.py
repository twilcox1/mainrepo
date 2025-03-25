import requests
import sys

def main():
    r = requests.get(
        "http://api.openweathermap.org/geo/1.0/direct?q=Greeley,CO,USA&limit=1&appid=48cb41fee32d3a70879a711f76c3dde8")

    re = r.json()
    long = float(re['data']['lon'])
    lat = float(re['data']['lat'])

    print(lat, long)

main()
