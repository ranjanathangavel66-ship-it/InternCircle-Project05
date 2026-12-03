import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    if not API_KEY or API_KEY == "YOUR_API_KEY_HERE":
        print("API key is missing. Please check your .env file.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 401:
            print("API key is not active yet. Please try again later.")
            return

        if response.status_code == 404:
            print("City not found. Please enter a valid city name.")
            return

        response.raise_for_status()
        data = response.json()

        print("\n------ WEATHER REPORT ------")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("----------------------------")

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.RequestException as error:
        print("Unable to get weather data:", error)


print("WELCOME TO WEATHER APP")

city = input("Enter city name: ").strip()

if city:
    get_weather(city)
else:
    print("Please enter a city name.")