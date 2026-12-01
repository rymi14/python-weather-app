"""Weather layer of the Weather App.

Requests the forecast from the Open-Meteo Forecast API and organizes
the response into structures ready to be displayed.
"""

from .api import api_request, parse_json, ApiError


def get_weather(location: dict, units: str) -> tuple[dict, dict, list, dict, list, dict]:
    """Fetch the forecast of a location and organize it by time range.

    Args:
        location: Geocoding result that holds latitude and longitude.
        units: "metric" (°C, km/h, mm) or "imperial" (°F, mph, in).

    Returns:
        A tuple of (current, current_units, daily_forecast, daily_units,
        hourly_forecast, hourly_units). Every forecast is a list of rows
        that pair a timestamp with its values.

    Raises:
        ApiError: If the request fails or the response does not contain
            the expected sections or fields.
    """
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
        "hourly": "temperature_2m,precipitation_probability,weather_code",
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
        "timezone": "auto",
        "forecast_days": 7
    }

    if units == "metric":
        params["temperature_unit"] = "celsius"
        params["wind_speed_unit"] = "kmh"
        params["precipitation_unit"] = "mm"
    elif units == "imperial":
        params["temperature_unit"] = "fahrenheit"
        params["wind_speed_unit"] = "mph"
        params["precipitation_unit"] = "inch"

    response = api_request(url, params)
    data = parse_json(response)

    current = data.get("current", {})
    current_units = data.get("current_units", {})
    hourly = data.get("hourly", {})
    hourly_units = data.get("hourly_units", {})
    daily = data.get("daily", {})
    daily_units = data.get("daily_units", {})
    if not current or not current_units or not hourly or not hourly_units or not daily or not daily_units:
        raise ApiError("The API response does not contain the expected weather data.")

    current_keys = [
        "time",
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "weather_code",
        "wind_speed_10m"
    ]

    hourly_keys = [
        "time",
        "temperature_2m",
        "weather_code",
        "precipitation_probability"
    ]

    daily_keys = [
        "time",
        "temperature_2m_max",
        "temperature_2m_min",
        "weather_code",
        "precipitation_probability_max"
    ]

    has_current_keys = all(key in current for key in current_keys)
    has_hourly_keys = all(key in hourly for key in hourly_keys)
    has_daily_keys = all(key in daily for key in daily_keys)
    if not has_current_keys or not has_hourly_keys or not has_daily_keys:
        raise ApiError("The API response is missing one or more expected fields.")

    # Pair each timestamp with its values so the display layer can
    # print one row per tuple.
    time_daily = daily["time"]
    max_temp = daily["temperature_2m_max"]
    min_temp = daily["temperature_2m_min"]
    prob_max = daily["precipitation_probability_max"]
    weather_codes_daily = daily["weather_code"]

    daily_forecast = list(zip(time_daily, max_temp, min_temp, prob_max, weather_codes_daily))

    time_hourly = hourly["time"]
    temp_hourly = hourly["temperature_2m"]
    prob_hourly = hourly["precipitation_probability"]
    weather_codes_hourly = hourly["weather_code"]

    hourly_forecast = list(zip(time_hourly, temp_hourly, prob_hourly, weather_codes_hourly))

    return (
        current,
        current_units,
        daily_forecast,
        daily_units,
        hourly_forecast,
        hourly_units
    )
