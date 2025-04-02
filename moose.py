import requests
import json

mooose = requests.get("https://moose.gg/manifest.webmanifest/")
moosejson = mooose.json()

print(moosejson)
