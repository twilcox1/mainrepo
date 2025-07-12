import requests
import sys
import json
import re

def main():
    city = re.split(" ",(input("What is your city & state? ")))
    if len(city) > 2:
        city_format = f"{city[0]}_{city[1]}{city[2]}"
    if len(city) == 2:
        city_format = f"{city[0]}{city[1]}"

    print(city_format)
    lat, lon = get_coords(city_format)
    current_temp = weather(lat, lon)
    print(f"current temp is {round(current_temp)}F")


def get_coords(location):

    convert_url = requests.get(
        f"http://api.openweathermap.org/geo/1.0/direct?q={location},USA&limit=1&appid=48cb41fee32d3a70879a711f76c3dde8")

    convert_data = convert_url.json()
    for a in convert_data:
        lon = round(a['lon'], 2)
        lat = round(a['lat'], 2)
        return lat, lon
    ##weather(lat, lon)

def weather(lat, lon):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid=48cb41fee32d3a70879a711f76c3dde8&units=imperial"
    temp_request = requests.get(url)
    temp = temp_request.json()
    current_temp = temp['main']['temp']
    return current_temp
    ##print(current_temp)


if __name__ == "__main__":
    main()
