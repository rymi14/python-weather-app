"""Command-line entry point of the Weather App.

Parses the arguments, walks through the requested cities and
coordinates the geocoding, fetching and display steps. An error in
one city does not stop the remaining ones.
"""

import argparse

from weather_app.api import ApiError
from weather_app.geocoding import city_coordinates
from weather_app.weather import get_weather
from weather_app.display import (
    select_location,
    display_location,
    display_current_weather,
    display_hourly_forecast,
    display_daily_forecast
)


def build_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Display a city's weather forecast using the Open-Meteo.com API",
        epilog=(
            "Examples\n"
            "  python3 main.py --cities Guanajuato\n"
            "  python3 main.py --cities Guanajuato León\n"
            '  python3 main.py --cities Guanajuato León Querétaro "Mexico City" --country MX\n'
            '  python3 main.py --cities "Los Angeles" "New York" --country US'
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        "-C", "--cities",
        nargs="+",
        required=True,
        help=(
            "Add the name of the city or cities (Guanajuato, León, Querétaro).\n"
            'If the cities have compound names, enclose them in quotation marks ("Mexico City" "New York").'
        )
    )

    parser.add_argument(
        "-c", "--country",
        help=(
            "Filter city results by country code (e.g. MX, US, ES).\n"
            "This country code applies to every city provided in this execution."
        )
    )

    parser.add_argument(
        "-u", "--units",
        choices=("metric", "imperial"),
        default="metric",
        help=(
            'Set measurement units: "metric" (°C, km/h, mm) '
            'or "imperial" (°F, mph, inches).\n'
            "Default: metric."
        )
    )

    return parser


def main(argv: list[str] | None = None) -> None:
    """Run the application for the cities received as arguments.

    Args:
        argv: Argument list to parse. Defaults to sys.argv[1:].
    """
    args = build_parser().parse_args(argv)

    cities = args.cities
    country = args.country
    units = args.units

    # Ignore repeated cities, keeping the order given by the user.
    seen = set()
    unique_cities = []

    for city in cities:
        normalized_city = city.lower()

        if normalized_city not in seen:
            seen.add(normalized_city)
            unique_cities.append(city)

    if len(unique_cities) > 10:
        print("Too many cities. Please enter up to 10 cities.")
        return

    for city in unique_cities:
        # One failing city must not interrupt the rest of the run.
        try:
            locations = city_coordinates(city, country)

            if not locations:
                continue

            selected_location = select_location(locations)
            if selected_location is None:
                continue

            weather_data = get_weather(selected_location, units)
            display_location(selected_location)

            current, current_units, daily_forecast, daily_units, hourly_forecast, hourly_units = weather_data
            display_current_weather(current, current_units)
            display_hourly_forecast(hourly_forecast, hourly_units)
            display_daily_forecast(daily_forecast, daily_units)

        except ApiError as error:
            print(f"Error while fetching data for {city}: {error}")
            continue


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by the user.")
