# import requests

# response = requests.get("https://wttr.in/Ahmedabad?format=j1")

# print(response.json()['current_condition'][0]["FeelsLikeC"])

import requests

def get_weather(city="surat"):
    response = requests.get(f"https://wttr.in/{city}?format=j1")

    print(response.json()['current_condition'][0]["FeelsLikeC"])

get_weather()