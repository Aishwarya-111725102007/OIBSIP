import requests

API_KEY = "1234567890abcdef1234567890abcdef"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print("City not found or API error.")
        return

    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print("\n--- Weather Report ---")
    print(f"City       : {city_name.title()}")
    print(f"Temperature: {temperature} °C")
    print(f"Humidity   : {humidity}%")
    print(f"Condition  : {condition.capitalize()}")

def main():
    print("Simple Weather App")
    city = input("Enter city name: ").strip()

    if city == "":
        print("City name cannot be empty.")
    else:
        get_weather(city)

main()

