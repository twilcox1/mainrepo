import requests
import sys

def main():
    r = requests.get(
        "http://api.openweathermap.org/geo/1.0/direct?q=Greeley,CO,USA&limit=1&appid=48cb41fee32d3a70879a711f76c3dde8")

    re = r.json()
    for a in re:
        lon = re.get(['lon'])
        lat = re.get(['lat'])
    print(lon, lat)

main()
