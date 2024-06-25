from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

OPENWEATHER_API_KEY = '475e9a977601d8d3959fbfe40ab31b77'
DEFAULT_CITY = 'London'

def get_weather_data(city):
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric'
    response = requests.get(url)
    print(response)
    return response.json()

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    city = data.get('city', DEFAULT_CITY)
    weather_data = get_weather_data(city)
    
    if 'main' not in weather_data or 'weather' not in weather_data:
        return jsonify({'error': 'Error retrieving weather data'}), 400
    
    return jsonify({
        'location': weather_data.get('name'),
        'temperature': weather_data['main']['temp'],
        'description': weather_data['weather'][0]['description']
    })

if __name__ == '__main__':
    app.run(debug=True)
