"""Presentation layer of the Weather App.

Formats the weather data as tables with weather icons and prints them
to the terminal. This layer never fetches or processes data.
"""

from datetime import datetime


# Translates Open-Meteo weather codes (WMO standards) into an icon
# and a human-readable description.
WEATHER_CODE = {
    0: "☀️  Clear sky",
    1: "🌤️  Mainly clear",
    2: "⛅️  Partly cloudy",
    3: "☁️  Overcast",
    45: "🌫️  Fog",
    48: "🌫️  Depositing rime fog",
    51: "🌦️  Light drizzle",
    53: "🌦️  Moderate drizzle",
    55: "🌦️  Dense drizzle",
    56: "🌧️  Light freezing drizzle",
    57: "🌧️  Dense freezing drizzle",
    61: "🌧️  Slight rain",
    63: "🌧️  Moderate rain",
    65: "🌧️  Heavy rain",
    66: "🌧️  Light freezing rain",
    67: "🌧️  Heavy freezing rain",
    71: "❄️  Slight snowfall",
    73: "❄️  Moderate snowfall",
    75: "❄️  Heavy snowfall",
    77: "❄️  Snow grains",
    80: "🌦️  Slight rain showers",
    81: "🌦️  Moderate rain showers",
    82: "🌦️  Violent rain showers",
    85: "🌨️  Slight snow showers",
    86: "🌨️  Heavy snow showers",
    95: "⛈️  Thunderstorm",
    96: "⛈️  Thunderstorm with slight hail",
    97: "⛈️  Heavy thunderstorm",
    99: "⛈️  Thunderstorm with heavy hail"
}


def select_location(results: list[dict]) -> dict | None:
    """Show the first candidates and let the user choose one.

    Args:
        results: Geocoding results obtained for the requested city.

    Returns:
        The chosen result, or None when the user moves to the next
        city or there is no input available.
    """
    print()
    # Only the first three candidates are offered.
    for num, result in enumerate(results[:3], start=1):
        print(f"{num}.- {result['name']} | {result.get('admin1') or ''} | {result.get('country') or ''}")
    print("0.- Next city.")

    while True:
        try:
            num_results = len(results[:3])
            selection = int(input(f"  Select a city (1-{num_results}): "))

            if selection == 0:
                return None

        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        except EOFError:
            print("\nNo input available. Finishing.")
            return None

        if selection < 0 or num_results < selection:
            print("Enter a valid option.")
            continue

        break
    return results[:3][selection - 1]


def display_location(result: dict) -> None:
    """Print the heading with the city, region and country."""
    parts = [
        result["name"].upper(),
        (result.get("admin1") or "").upper(),
        (result.get("country") or "").upper()
    ]

    heading = ", ".join(part for part in parts if part)

    print()
    print("".center(115, "="))
    print(heading.center(115))
    print("".center(115, "="))


def display_current_weather(current: dict, current_units: dict) -> None:
    """Print the current weather conditions as a single-row table."""
    CW = "CURRENT WEATHER"
    print("".center(115, "="))
    print(CW.center(115))
    print("".center(115, "="))
    print(
        f"|  {'Date:':<17}|"
        f"  {'Temperature:':<13}|"
        f"  {'Feels like:':<12}|"
        f"  {'Humidity:':<10}|"
        f"  {'Wind speed:':<13}|"
        f"  {'Weather:':<31}|"
    )
    print("".center(115, "-"))

    date_cw = datetime.fromisoformat(current["time"]).strftime("%d/%m/%Y %H:%M")
    temperature_cw = f"{current['temperature_2m']}{current_units['temperature_2m']}"
    feels_like_cw = f"{current['apparent_temperature']}{current_units['apparent_temperature']}"
    humidity_cw = f"{current['relative_humidity_2m']}{current_units['relative_humidity_2m']}"
    wind_speed_cw = f"{current['wind_speed_10m']}{current_units['wind_speed_10m']}"
    description_cw = WEATHER_CODE.get(current["weather_code"], "Unknown weather condition")

    print(
        f"|  {date_cw:<17}|"
        f"  {temperature_cw:<13}|"
        f"  {feels_like_cw:<12}|"
        f"  {humidity_cw:<10}|"
        f"  {wind_speed_cw:<13}|"
        f"  {description_cw:<31}|"
    )


def display_hourly_forecast(hourly_forecast: list, hourly_units: dict) -> None:
    """Print the next 24 hours of the forecast, one row per hour."""
    HF = "HOURLY FORECAST"
    print("".center(115, "="))
    print(HF.center(115))
    print("".center(115, "="))
    print(
        f"|  {'Date:':<18}|"
        f"  {'Temperature:':<13}|"
        f"  {'Precip. prob.:':<15}|"
        f"  {'Weather:':<56}|"
    )
    print("".center(115, "-"))

    for date_h, temp, precipitation_h, code in hourly_forecast[:24]:
        date = datetime.fromisoformat(date_h).strftime("%d/%m/%Y %H:%M")
        temperature = f"{temp}{hourly_units['temperature_2m']}"
        precip_prob = f"{precipitation_h}{hourly_units['precipitation_probability']}"
        description_h = WEATHER_CODE.get(code, "Unknown weather condition")

        print(
            f"|  {date:<18}|"
            f"  {temperature:<13}|"
            f"  {precip_prob:<15}|"
            f"  {description_h:<56}|"
        )


def display_daily_forecast(daily_forecast: list, daily_units: dict) -> None:
    """Print the seven-day forecast, one row per day."""
    DF = "DAILY FORECAST"
    print("".center(115, "="))
    print(DF.center(115))
    print("".center(115, "="))
    print(
        f"|  {'Date:':<13}|"
        f"  {'Max temp.:':<11}|"
        f"  {'Min temp.:':<11}|"
        f"  {'Precip. prob.:':<15}|"
        f"  {'Weather:':<49}|"
    )
    print("".center(115, "-"))

    for date_d, max_temp, min_temp, precipitation, code in daily_forecast:
        date = datetime.fromisoformat(date_d).strftime("%d/%m/%Y")
        temperature_max = f"{max_temp}{daily_units['temperature_2m_max']}"
        temperature_min = f"{min_temp}{daily_units['temperature_2m_min']}"
        precip_prob = f"{precipitation}{daily_units['precipitation_probability_max']}"
        description_d = WEATHER_CODE.get(code, "Unknown weather condition")

        print(
            f"|  {date:<13}|"
            f"  {temperature_max:<11}|"
            f"  {temperature_min:<11}|"
            f"  {precip_prob:<15}|"
            f"  {description_d:<49}|"
        )
    print("".center(115, "="))
    print()
