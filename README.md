# Weather App

A command-line weather application written in Python. Get the current
conditions, the next 24 hours and the 7-day forecast for one or more
cities using the free [Open-Meteo](https://open-meteo.com/) API —
**no API key required**.

## Features

- Current weather, hourly forecast (24 h) and daily forecast (7 days)
- Search by city name with an interactive selection of candidates
- Optional country filter and metric/imperial units
- Several cities in a single run, with duplicate detection
- Robust error handling: connection failures, timeouts, HTTP errors,
  invalid JSON and unknown cities — an error in one city never stops
  the rest of the run
- Weather icons for every condition (WMO weather codes)

## Requirements

- Python 3.10+
- `requests` (managed through `requirements.txt`)
- An internet connection

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd Weather-App

# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate      # macOS / Linux
# .venv\Scripts\activate       # Windows (PowerShell)

# Install the dependencies
pip install -r requirements.txt
```

## Usage

```text
python3 main.py -C CITY [CITY ...] [-c CODE] [-u {metric,imperial}]
```

### Options

| Option | Description |
| --- | --- |
| `-C`, `--cities` | **Required.** One or more city names. Enclose compound names in quotation marks (`"Mexico City"`). |
| `-c`, `--country` | Filter the results by ISO country code (e.g. `MX`, `US`, `ES`). Applies to every city in the run. |
| `-u`, `--units` | `metric` (°C, km/h, mm) or `imperial` (°F, mph, in). Defaults to `metric`. |
| `-h`, `--help` | Show the help message and exit. |

### Examples

```bash
python3 main.py --cities Guanajuato
python3 main.py --cities Guanajuato León
python3 main.py --cities Guanajuato León Querétaro "Mexico City" --country MX
python3 main.py --cities "Los Angeles" "New York" --country US
python3 main.py --cities Madrid --units imperial
```

When a city matches several places, the application lists the first
three candidates and asks you to choose one (enter `0` to move on to
the next city):

```text
1.- Mexico City | Mexico City | Mexico
0.- Next city.
  Select a city (1-1): 1
```

## Example output

```text
===================================================================================================================
                                     MEXICO CITY, MEXICO CITY, MEXICO
===================================================================================================================
===================================================================================================================
                                         CURRENT WEATHER
===================================================================================================================
|  Date             |  Temperature: |  Feels like: |  Humidity: |  Wind speed:  |  Weather:                       |
-------------------------------------------------------------------------------------------------------------------
|  30/11/2026 23:15 |  12.1°C       |  11.5°C      |  81%       |  1.8km/h      |  ☀️  Clear sky                  |
===================================================================================================================
                                          HOURLY FORECAST
===================================================================================================================
|  Date              |  Temperature: |  Precip. prob.: |  Weather:                                                |
-------------------------------------------------------------------------------------------------------------------
|  30/11/2026 00:00  |  9.9°C        |  0%             |  ☀️  Clear sky                                           |
|  30/11/2026 01:00  |  9.0°C        |  0%             |  ☀️  Clear sky                                           |
|  30/11/2026 02:00  |  8.4°C        |  0%             |  ☀️  Clear sky                                           |
...                                         (24 hourly rows in total)
===================================================================================================================
                                                   DAILY FORECAST
===================================================================================================================
|  Date:        |  Max temp.: |  Min temp.: |  Precip. prob.: |  Weather:                                         |
-------------------------------------------------------------------------------------------------------------------
|  30/11/2026   |  19.0°C     |  5.9°C      |  0%             |  ☁️  Overcast                                     |
|  01/12/2026   |  20.2°C     |  6.0°C      |  0%             |  🌫️  Fog                                          |
|  02/12/2026   |  20.9°C     |  7.4°C      |  0%             |  ⛅️  Partly cloudy                                |
...                                         (7 daily rows in total)
===================================================================================================================
```

## Project structure

```text
Weather-App/
├── main.py               # Command-line entry point
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Files excluded from Git (venv, caches, etc.)
├── LICENSE               # MIT license
└── weather_app/
    ├── __init__.py       # Package marker
    ├── api.py            # HTTP requests, error handling and JSON parsing
    ├── geocoding.py      # City names → candidate coordinates
    ├── weather.py        # Forecast requests and data organization
    └── display.py        # Terminal output: tables and weather icons
```

### Module responsibilities

| Module | Responsibility |
| --- | --- |
| `main.py` | Parses the arguments and coordinates the geocoding, fetching and display steps. |
| `weather_app/api.py` | Sends the HTTP requests and translates every failure into a single `ApiError`. |
| `weather_app/geocoding.py` | Resolves a city name into a list of candidate locations. |
| `weather_app/weather.py` | Requests the forecast and reshapes the response into display-ready rows. |
| `weather_app/display.py` | Prints the results as formatted tables with weather icons. |

## Error handling

Failures are raised as `ApiError` in the HTTP layer (chained to the
original exception with `raise ... from ...`) and caught **per city** in
`main.py`, so one failed lookup never interrupts the others. Covered
cases:

- Connection failures and timeouts (10 s limit)
- Non-success HTTP responses (e.g. `404 Not Found`)
- Bodies that are not valid JSON
- Responses missing the expected sections or fields
- Cities that are not found

## APIs used

- [Open-Meteo Forecast API](https://open-meteo.com/en/docs)
- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
