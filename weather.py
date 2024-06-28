from flask import Flask, request, jsonify
import requests
import re
import os
from datetime import datetime
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

app = Flask(__name__)

OPENWEATHER_API_KEY = os.getenv('475e9a977601d8d3959fbfe40ab31b77')
DEFAULT_CITY = 'London'
MODEL_NAME = 'gpt2'  # Replace with your chosen model from Hugging Face

# Load the model and tokenizer
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def get_weather_data(city):
    try:
        url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric'
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.json()
    except requests.RequestException as e:
        return {'error': str(e)}

def preprocess_name(input_text):
    """
    Extract and return the first name from the input text.
    """
    introduction_phrases = ["my name is", "i am", "i'm","My name's","You can call me","I go by","They call me"]
    for phrase in introduction_phrases:
        if input_text.lower().startswith(phrase):
            input_text = input_text[len(phrase):].strip()
            break

    words = input_text.split()

    if len(words) > 1 and re.match(r'^[A-Z]\.?$', words[0], re.IGNORECASE):
        return words[1]

    return words[0]

def capitalize_first_letter(word):
    """
    Capitalize the first letter of the word.
    """
    return word.capitalize()

def convert_unix_to_readable(unix_time):
    """
    Convert Unix timestamp to a readable format.
    """
    return datetime.utcfromtimestamp(unix_time).strftime('%Y-%m-%d %H:%M:%S')

def generate_weather_response(city, weather_data):
    """
    Generate a weather response using a language model.
    """
    weather_info = (
        f"The current weather in {city} is as follows:\n"
        f"Temperature: {weather_data['main']['temp']}°C\n"
        f"Description: {weather_data['weather'][0]['description']}\n"
        f"Humidity: {weather_data['main']['humidity']}%\n"
        f"Pressure: {weather_data['main']['pressure']} hPa\n"
        f"Wind Speed: {weather_data['wind']['speed']} m/s\n"
        f"Wind Direction: {weather_data['wind']['deg']}°\n"
        f"Cloudiness: {weather_data['clouds']['all']}%\n"
        f"Visibility: {weather_data.get('visibility', 'N/A')} meters\n"
        f"Sunrise: {convert_unix_to_readable(weather_data['sys']['sunrise'])}\n"
        f"Sunset: {convert_unix_to_readable(weather_data['sys']['sunset'])}\n"
        f"Feels Like: {weather_data['main']['feels_like']}°C"
    )
    input_text = f"Generate a detailed weather report for the following data: {weather_info}"
    inputs = tokenizer(input_text, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=200)
    generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return generated_text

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
    
    if 'error' in weather_data:
        return jsonify({'error': weather_data['error']}), 500
    
    if 'main' not in weather_data or 'weather' not in weather_data:
        return jsonify({'error': 'Sorry, I could not find weather data for that city. Please check the city name.'}), 200
    
    weather_response = generate_weather_response(city, weather_data)
    
    return jsonify({'weather_response': weather_response})

if __name__ == '__main__':
    app.run(debug=True)
