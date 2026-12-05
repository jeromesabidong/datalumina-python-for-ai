from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
from weather_api import forecast as weather_forecast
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

request_params = {
    "daily": "temperature_2m_min,temperature_2m_max",
    "start_date": start_date, 
    "end_date": end_date
}
data = weather_forecast(lat, lon, request_params)

# ------- pandas --------
daily_data = data['daily']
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