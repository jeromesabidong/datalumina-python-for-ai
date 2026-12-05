import requests

base_url = f"https://api.open-meteo.com/v1"

def get_location_temp_json(latitude, longitude, default_info = "temperature_2m"):
    endpoint = f"/forecast?longitude={longitude}&latitude={latitude}&current={default_info}"

    return requests.get(f"{base_url}{endpoint}").json()


latitude = 48.85
longitude = 2.35

data = get_location_temp_json(latitude, longitude)

curr_temperature = data["current"]["temperature_2m"]
unit = data["current_units"]["temperature_2m"]

print(f"It's {curr_temperature}{unit} now!")