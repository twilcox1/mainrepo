import requests
import json

mooose = requests.get("https://moose.gg/vip/")
moosejson = mooose.json()

print(moosejson)
