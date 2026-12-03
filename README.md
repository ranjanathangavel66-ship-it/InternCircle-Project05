# Weather App with Live OpenWeather API

## Project Overview
This is a beginner-friendly Python Weather App that fetches live weather information using the OpenWeather API.

## Features
- Get weather information by city name.
- Display temperature in Celsius.
- Display feels-like temperature.
- Display humidity.
- Show weather description.
- Handle invalid city names and API errors.

## Technologies Used
- Python
- Requests
- Python-dotenv
- OpenWeather API

## Installation
Install the required packages:

```bash
python -m pip install requests python-dotenv
```

## API Key Setup
1. Create an API key from OpenWeather.
2. Create a `.env` file in the project folder.
3. Add your key as:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

4. Never upload the `.env` file to GitHub.

## How to Run

```bash
python weather_app.py
```

Enter a city name to view its weather information.

## Security
The API key is stored in a `.env` file and loaded using Python-dotenv. The `.env` file is excluded from Git using `.gitignore`.

## Project Status
Weather app implementation completed. Live API testing will be done after the API key becomes active.