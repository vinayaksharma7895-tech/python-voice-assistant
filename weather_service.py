import openmeteo_requests
import requests_cache
from retry_requests import retry

# /////cache and retry
cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session=retry_session)

# ////////supported cities////////
LOCATIONS = {
    "delhi": (28.6139, 77.2090),
    "gurgaon": (28.4595, 77.0266),
    "noida": (28.5355, 77.3910),
    "mumbai": (19.0760, 72.8777),
    "shamli": (29.4495, 77.3191),
    "muzaffarnagar": (29.4723, 77.7040)
}

def get_weather(city_name: str = "delhi") -> str:
    city_name = city_name.lower()
    if city_name not in LOCATIONS:
        return f"Sorry, I don't have data for {city_name}"

    lat, lon = LOCATIONS[city_name]

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": ["temperature_2m", "relative_humidity_2m", "rain", "wind_speed_10m"],
        "timezone": "auto",
    }

    try:
        responses = openmeteo.weather_api(url, params=params)
        if not responses:
            return "Weather service unavailable"

        response = responses[0]
        current = response.Current()
        temp = round(current.Variables(0).Value(), 1)
        humidity = round(current.Variables(1).Value(), 1)
        rain = round(current.Variables(2).Value(), 1)
        wind = round(current.Variables(3).Value(), 1)
        return (f"{city_name.capitalize()} weather: "
                f"Temperature {temp}°C, "
                f"Humidity {humidity}%, "
                f"Rain {rain}mm, "
                f"Wind {wind}km/h")
    except:
        return "Unable to fetch weather data"
