import requests
import json

mooose = requests.get("https://moose.gg/index.php?app=moose&amp;module=vip&amp;controller=wizard")
    ##"https://moose.gg/manifest.webmanifest/")
moosejson = mooose.json()

print(moosejson)
