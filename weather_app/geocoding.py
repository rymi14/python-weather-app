"""Geocoding layer of the Weather App.

Turns a city name into a list of candidate locations using the
Open-Meteo Geocoding API.
"""

from .api import api_request, parse_json


def city_coordinates(city: str, country: str | None = None) -> list[dict] | None:
    """Search for places whose name matches the given city.

    Args:
        city: Name of the city to search for.
        country: Optional ISO 3166-1 alpha-2 country code (for
            example, "MX") to restrict the results.

    Returns:
        A list of candidate results, or None when nothing matches.

    Raises:
        ApiError: If the geocoding request fails.
    """
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 10,
        "language": "en",
        "format": "json"
    }

    if country is not None:
        params["countryCode"] = country.upper()

    response = api_request(url, params)

    data = parse_json(response)

    results = data.get("results", [])
    if not results:
        print("\nThe city was not found.\n")
        return None

    return results
