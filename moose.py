import requests
import json

mooose = requests.get("https://moose.gg/index.phpap?p=moose&module=vip&controller=wizard")
moosejson = mooose.json()

print(moosejson)
