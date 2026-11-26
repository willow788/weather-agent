import requests


class weatherClient:

    GEOCODING_URL = (
        "https://geocoding-api.open-meteo.com/v1/search"
    )

    FORECAST_URL = (
        "https://api.open-meteo.com/v1/forecast"
    
    )

    def __init__(self, location, state, country):
        self.location = location
        self.state = state
        self.country = country
        self.latitude = None
        self.longitude = None

    def get_coordinates(self):
        params = {
            "name": self.location,
            "count": 10,
            "language": "en",
            "format": "json",
        }
        response = requests.get(
            self.GEOCODING_URL, params=params, timeout=10
        )

        response.raise_for_status()

        results = response.json().get("results", [])

        for places in results:
            if(
                places.get("name", "").casefold() == self.location.casefold()
                and self.state.casefold() in places.get("admin1", "").casefold()
                and places.get("country") == self.country
            ):
                return {
                    "latitude": places.get("latitude"),
                    "longitude": places.get("longitude"),
                    "name": places.get("name"),
                }
        raise ValueError(
            f"Location '{self.location}' not found in {self.state}, {self.country}"
        )

    def get_weather(self):
        coordinates = self.get_coordinates()

        params = {
            "latitude": coordinates["latitude"],
            "longitude": coordinates["longitude"],
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "is_day",
                "precipitation",
                "weather_code",
                "wind_speed_10m",
            ],
            "hourly": [
                "temperature_2m",
                "precipitation_probability",
                "relative_humidity_2m",
                "uv_index",
            ],
            "daily": [
                "weather_code",
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_probability_max",
                "sunrise",
                "sunset",
                "wind_speed_10m_max",
            ],
            "timezone": "Asia/Kolkata",
            "forecast_days": 1,
        }

        response = requests.get(
            self.FORECAST_URL,
            params=params,
            timeout=20,
        )
        response.raise_for_status()

        return {
            "location": coordinates["name"],
            "latitude": coordinates["latitude"],
            "longitude": coordinates["longitude"],
            "data": response.json(),
        }