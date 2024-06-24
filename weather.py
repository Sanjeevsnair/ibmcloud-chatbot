import datetime as dt
import requests

api_key = "475e9a977601d8d3959fbfe40ab31b77"
location = "London"
sampleUrl = "https://api.openweathermap.org/data/2.5/weather?" 

url = sampleUrl + "appid=" + api_key + "&q=" + location

response = requests.get(url).json()

kelvin = response['main']['temp']
roundVal = kelvin - 273.15
temperature = format(roundVal, ".1f")
