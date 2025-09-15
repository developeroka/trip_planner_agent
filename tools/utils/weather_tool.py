import requests
from geopy.geocoders import Nominatim
from decouple import config

class WeatherTool:
        BASE_URL = f"https://api.open-meteo.com/v1/forecast"

        @staticmethod
        def get_city_weather(city: str):
                try:
                        geolocator = Nominatim(user_agent=config('GEO_AGENT'))
                        location = geolocator.geocode(city)
                        lat = location.latitude
                        lon = location.longitude
                        url = f"{WeatherTool.BASE_URL}?latitude={lat}&longitude={lon}&current_weather=true"
                        response = requests.get(url)
                        if response.status_code == 200:
                                data = response.json()
                                current = data.get('current_weather')
                                return {
                                        "timezone": data["timezone"],
                                        "datetime": current.get("time"),
                                        "temperature": current.get("temperature"),
                                        "windspeed": current.get("windspeed")}
                except Exception as e:
                        return {"error": f"Could not fetch time for {city} with error: {e}"}