"""HTTP layer of the Weather App.

Sends requests to the Open-Meteo API, checks the responses and parses
their JSON content. All failures are raised as ApiError so the callers
can decide how to handle them.
"""

try:
    import requests
except ModuleNotFoundError:
    print("Required library is not installed (requests).")
    print("To install it, run the following in your terminal:")
    print("    pip install -r requirements.txt")
    print("Or, if you are using a virtual environment, use:")
    print("    source .venv/bin/activate && pip install -r requirements.txt")
    raise SystemExit(1) from None


class ApiError(Exception):
    """Error querying the Open-Meteo API."""


def api_request(url: str, params: dict) -> requests.Response:
    """Send a GET request and return the server response.

    Args:
        url: Endpoint to request.
        params: Query parameters sent along with the request.

    Returns:
        The response when the request succeeds.

    Raises:
        ApiError: If the server answers with an error status, the
            request times out or the connection fails.
    """
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        return response

    except requests.exceptions.HTTPError as http_error:
        raise ApiError(f"HTTP error: {http_error.response.status_code} {http_error.response.reason}") from http_error

    except requests.exceptions.Timeout as timeout:
        raise ApiError(f"Request timeout: {timeout}") from timeout

    except requests.exceptions.ConnectionError as connection_error:
        raise ApiError(f"Connection error: {connection_error}") from connection_error


def parse_json(response: requests.Response) -> dict:
    """Decode the JSON body of a response.

    Args:
        response: Response returned by api_request.

    Returns:
        The decoded content as a dictionary.

    Raises:
        ApiError: If the body is not valid JSON.
    """
    try:
        return response.json()

    except requests.exceptions.JSONDecodeError as json_error:
        raise ApiError(f"Invalid JSON response: {json_error}") from json_error
