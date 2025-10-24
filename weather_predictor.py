import random
from datetime import datetime

city = input("Enter city name: ")

hour = datetime.now().hour
if 5 <= hour < 12:
    time_of_day = "Morning"
elif 12 <= hour < 17:
    time_of_day = "Afternoon"
elif 17 <= hour < 20:
    time_of_day = "Evening"
else:
    time_of_day = "Night"

temp_c = random.randint(15, 40)
feels_like = temp_c + random.randint(-2, 3)
temp_f = round((temp_c * 9/5) + 32, 1)
weather = random.choice(["Sunny", "Cloudy", "Rainy", "Windy", "Stormy"])
humidity = random.randint(40, 90)
wind = random.randint(5, 25)
rain_chance = random.randint(0, 100)
uv_index = round(random.uniform(0, 11), 1)
aqi = random.randint(0, 300)

if temp_c < 20:
    suggestion = "Wear a jacket or sweater."
elif temp_c < 30:
    suggestion = "Light clothing is fine."
else:
    suggestion = "Stay cool and drink water."

if rain_chance > 70:
    suggestion += " Don’t forget an umbrella!"
if uv_index > 7:
    suggestion += " Wear sunglasses and apply sunscreen."
if aqi > 150:
    suggestion += " Air quality is poor, consider a mask."

if aqi <= 50:
    aqi_status = "Good"
elif aqi <= 100:
    aqi_status = "Moderate"
elif aqi <= 150:
    aqi_status = "Unhealthy for Sensitive Groups"
elif aqi <= 200:
    aqi_status = "Unhealthy"
elif aqi <= 300:
    aqi_status = "Very Unhealthy"
else:
    aqi_status = "Hazardous"

print(f"\n📍 City: {city} | {time_of_day}")
print(f"🌡️ Temperature: {temp_c}°C / {temp_f}°F | Feels Like: {feels_like}°C")
print(f"☁️ Condition: {weather}")
print(f"💧 Humidity: {humidity}%")
print(f"💨 Wind Speed: {wind} km/h")
print(f"🌧️ Chance of Rain: {rain_chance}%")
print(f"🔆 UV Index: {uv_index}")
print(f"🌫️ Air Quality Index: {aqi} ({aqi_status})")
print(f"👕 Advice: {suggestion}")

