from datetime import datetime
import os
from flask import Flask, request, jsonify
import requests
import re

app = Flask(__name__)

OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY','475e9a977601d8d3959fbfe40ab31b77')
DEFAULT_CITY = 'London'

def get_weather_data(city):
    try:
        url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric'
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.json()
    except requests.RequestException as e:
        return {'error': str(e)}

def preprocess_name(input_text):
    
    introduction_phrases = ["my name is", "i am", "i'm","My name's","You can call me","I go by","They call me"]
    for phrase in introduction_phrases:
        if input_text.lower().startswith(phrase):
            input_text = input_text[len(phrase):].strip()
            break
    # Split the input text into words
    words = input_text.split()
    
    # Check for cases where the first word is an initial
    if len(words) > 1 and re.match(r'^[A-Z]\.?$', words[0], re.IGNORECASE):
        # Return the second word which should be the first name
        return words[1]
    
    # Otherwise, return the first word as the first name
    return words[0]


def capitalize_first_letter(word):
    return word.capitalize()

def convert_unix_to_readable(unix_time):
    """
    Convert Unix timestamp to a readable format.
    """
    return datetime.utcfromtimestamp(unix_time).strftime('%Y-%m-%d %H:%M:%S')

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    city = data.get('city', DEFAULT_CITY)
    
    if 'input' in data:
        processed_name = preprocess_name(data['input'])
        return jsonify({'processed_name': processed_name}), 200
    
    if 'word' in data:
        capitalized_word = capitalize_first_letter(data['word'])
        return jsonify({'capitalized_word': capitalized_word}), 200
    
    weather_data = get_weather_data(city)
    location = weather_data.get('name')
    description = weather_data['weather'][0]['description']
    temperature = weather_data['main']['temp']
    
    chatbot_response = f"The weather in {location} is currently {description} with a temperature of {temperature}°C."
    
    if 'weather' not in weather_data:
        return jsonify({'error': f'Sorry, I could not find weather data for {city}. Please check the city name.'}), 400

    return jsonify({
        'location': weather_data.get('name'),
        'temperature': weather_data['main']['temp'],
        'description': weather_data['weather'][0]['description'],
        'weather_icon': weather_data['weather'][0]['icon'],
        'humidity': weather_data['main']['humidity'],
        'pressure': weather_data['main']['pressure'],
        'wind_speed': weather_data['wind']['speed'],
        'wind_direction': weather_data['wind']['deg'],
        'cloudiness': weather_data['clouds']['all'],
        'visibility': weather_data.get('visibility', 'N/A'),
        'sunrise': convert_unix_to_readable(weather_data['sys']['sunrise']),
        'sunset': convert_unix_to_readable(weather_data['sys']['sunset']),
        'feels_like': weather_data['main']['feels_like'],
        'chatbot_response': chatbot_response,
        'response': 'Hello!😊'
    })

@app.route('/')
def home():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True)
