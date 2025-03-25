import requests
import sys

def main():
    r = requests.get(
        "http://api.openweathermap.org/geo/1.0/direct?q={Greeley},{CO},{USA}&limit={1}&appid={API key}")
