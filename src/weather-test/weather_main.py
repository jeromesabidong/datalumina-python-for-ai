import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# calculate date range
today = datetime.now()
week_ago = today - timedelta(days=7)

# format dates for api
date_format = "%Y-%m-%d"
start_date = week_ago.strftime(date_format)
end_date = today.strftime(date_format)

# my location weather
lat = 37.54622
lon = 126.8468
url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_min,temperature_2m_max&start_date={start_date}&end_date={end_date}"

response = requests.get(url)
data = response.json()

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

daily_data = data['daily']

# ------- pandas --------
df = pd.DataFrame({
    'date': daily_data['time'], 
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

df['date'] = pd.to_datetime(df['date'])

# ------- matplotlib --------
# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('data/weather_chart.png')
plt.show()

# -------- os ---------
if not os.path.exists('data'):
    os.makedirs('data')

df.to_csv('data/paris_weather.csv', index=False)
print("Data saved to data/paris_weather.csv")