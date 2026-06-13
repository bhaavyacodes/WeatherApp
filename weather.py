import requests

city = input("Enter city name: ").strip()

try:
    geo_url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1"
    )

    geo_response = requests.get(geo_url)
    geo_data = geo_response.json()

    if "results" not in geo_data:
        print("City not found.")
        exit()

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]
    city_name = location["name"]

    weather_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m"
    )

    weather_response = requests.get(weather_url)
    weather_data = weather_response.json()

    temperature = weather_data["current"]["temperature_2m"]
    humidity = weather_data["current"]["relative_humidity_2m"]

    print("\nWeather Information")
    print("-" * 30)
    print(f"City: {city_name}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")

except requests.exceptions.RequestException:
    print("Error: Unable to connect to the weather service.")