import requests
import json

mooose = requests.get("https://moose.gg/index.phpap?")
moosejson = mooose.json()

print(moosejson)
