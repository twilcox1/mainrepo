import requests
import json
from bs4 import BeautifulSoup

s = requests.Session()

s.get('https://moose.gg/vip/')

cookies = s.cookies
for cookie in cookies:
    print(cookie.name, cookie.value)


##soup = BeautifulSoup("<p>Some<b>bad<i>HTML")

##url = "https://moose.gg/index.php?app=moose&module=vip&controller=wizard"
##data = {
##    "m_vipwizard_pacakges_form_submitted": "1",
##    "csrfKey": "7bb6ac7ea0a127c68431f3ddcabe73a4"
##}

##response = requests.post(url, data=data)
##print(response.text)

##mooose = requests.get("https://moose.gg/index.php?app=moose&amp;module=vip&amp;controller=wizard", method="post", encoding=")
##    ##"https://moose.gg/manifest.webmanifest/")
##moosejson = mooose.json()

##print(moosejson)
