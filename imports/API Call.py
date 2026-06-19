# import requests
# response = requests.get("http://www.official-joke-api.appspot.com/random_joke")

# data= response.json()

# print(data["setup"])
# print(data["punchline"])

# city= input("enter city: ")
# response= requests.get(f"https://wttr.in/{city}?format=3")
# print(response.text)

# response= requests.get("https://dog.ceo/api/breeds/image/random")

# data= response.json()
# print(data['message'])

# response= requests.get("https://uselessfacts.jsph.pl/today.json?english")
# data= response.json()

# print(data["text"])

# name= input("enter a name :")
# response= requests.get(f"https://api.agify.io?name={name}")
# data= response.json()
# print(data["age"])

import yfinance as yf
gas= yf.Ticker("NG=F")

print(gas.info['currentPrice'])