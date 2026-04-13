import requests

def get_weather(city):
    # This is your unique key from OpenWeatherMap
    api_key = "f53bda505ad2bd4c031e73ff6a1cea9b"
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    # These parameters are sent to the website to get the right data
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Metric ensures Celsius
    }

    try:
        # Step A: Ask the website for data
        response = requests.get(base_url, params=params)
        
        # Step B: Turn that data into a Python Dictionary (JSON)
        data = response.json()

        # Step C: Check if the request worked (200 = Success)
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            
            print(f"\n--- {city.upper()} ---")
            print(f"Temperature: {temp}°C")
            print(f"Sky: {desc.capitalize()}")
        else:
            print(f"❌ Error: {data['message']}")

    except Exception as e:
        print(f"❌ Connection Error: {e}")

# The main loop that keeps the program running
if __name__ == "__main__":
    while True:
        user_city = input("\nEnter city (or 'exit'): ").strip()
        if user_city.lower() == 'exit':
            break
        get_weather(user_city)
