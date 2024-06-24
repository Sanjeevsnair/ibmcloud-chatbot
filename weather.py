import requests

# Replace with your OpenWeatherMap API key
api_key = "475e9a977601d8d3959fbfe40ab31b77"

# Replace with your desired location (city name or zip code)
location = "New York"

# Build the API request URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"  # Metric units for Celsius

# Send the API request and capture the response
response = requests.get(url)

# Check for successful API call
if response.status_code == 200:
    # Parse the JSON response
    weather_data = response.json()
    # Extract relevant weather information (modify as needed)
    temperature = weather_data["main"]["temp"]
    humidity = weather_data["main"]["humidity"]
else:
    # Handle API call failure (display error message)
    temperature = "N/A"
    humidity = "N/A"
