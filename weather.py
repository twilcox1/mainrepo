import requests
import sys
import json

def main():
    r = requests.get(
        "http://api.openweathermap.org/geo/1.0/direct?q=Greeley,CO,USA&limit=1&appid=48cb41fee32d3a70879a711f76c3dde8")

    re = r.json()
    for a in re:
        lon = round(a['lon'], 2)
        lat = round(a['lat'], 2)
    print(lon, lat)
    weather(lat, lon)

def weather(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat=40.42&lon=-104.71&appid=48cb41fee32d3a70879a711f76c3dde8"
    temp_request = requests.get(url)
    temp = temp_request.json
    print(temp)
    print(temp_request)
    ##for a in temp:
    ##    current_temp = temp['temp']
    ##print(current_temp)



main()
