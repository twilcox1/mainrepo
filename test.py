import requests

url = 'https://api.openweathermap.org/data/2.5/weather?q=Greeley&appid=48cb41fee32d3a70879a711f76c3dde8'
content = []
content = requests.get(url)

print(content)
