
import json

from config import (
    LOCATION,
    STATE,
    COUNTRY,
)

from weather_api import weatherClient


def main():

    client = weatherClient(
        location=LOCATION,
        state=STATE,
        country=COUNTRY
    )

    weather = client.get_weather()

    print("\n===== MORNING WEATHER AGENT =====")

    print(
        json.dumps(
            weather,
            indent=4
        )
    )


if __name__ == "__main__":
    main()

