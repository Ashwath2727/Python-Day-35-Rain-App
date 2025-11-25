import requests
import pywhatkit

MY_LAT = 17.460498
MY_LONG = 78.536642
api_key = "" # add api key

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"

parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": api_key,
    "cnt": 4
}

response = requests.get(OWM_Endpoint, params=parameters)
response.raise_for_status()
# print(response)
# print(response.json())

data = response.json()["list"]

will_rain = False
for item in data:
    # print(item["weather"][0])

    if int(item["weather"][0]["id"]) < 700:
        print(item["weather"][0])
        will_rain = True

if not will_rain:
    pywhatkit.sendwhatmsg("+918124663408", "Bring an umbrella!", 21, 47)
    print("Bring an umbrella!")

