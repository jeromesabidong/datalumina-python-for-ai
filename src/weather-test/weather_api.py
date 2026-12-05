# extract the API calls for the meteo API
# manually for testing
import requests

BASE_URL = "https://api.open-meteo.com/v1"

# sample response
sample_response = """{
'latitude': 37.55, 
'longitude': 126.875, 
'generationtime_ms': 0.05137920379638672, 
'utc_offset_seconds': 0, 
'timezone': 'GMT', 
'timezone_abbreviation': 'GMT', 
'elevation': 25.0, 
'daily_units': {'time': 'iso8601', 'temperature_2m_min': '°C', 'temperature_2m_max': '°C'}, 
'daily': {
    'time': ['2026-11-28', '2026-11-29', '2026-11-30', '2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-05'], 
    'temperature_2m_min': [-1.8, -0.9, 5.6, 2.1, 4.0, 0.6, 1.9, 5.0], 
    'temperature_2m_max': [7.5, 5.7, 14.2, 11.2, 10.1, 10.5, 9.4, 9.8]
    }
}
"""

def forecast(lat, lon, additional_params = {"current": "temperature_2m"}):
    return get_location_weather(lat, lon, additional_params)

def get_location_weather(latitude, longitude, additional_params = {"current": "temperature_2m"}):
    params = {
        "latitude": latitude, 
        "longitude": longitude
    }

    # expects to merge params with additional params
    params.update(additional_params)

    response = requests.get(f"{BASE_URL}/forecast", params=params)
    return response.json()