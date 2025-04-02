import requests
import json

mooose = requests.get("https://moose.gg/index.php?app=moose&amp;module=vip&amp;controller=wizard", method="post", encoding=")
    ##"https://moose.gg/manifest.webmanifest/")
moosejson = mooose.json()

print(moosejson)
