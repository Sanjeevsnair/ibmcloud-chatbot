const express = require('express');
const bodyParser = require('body-parser');
const axios = require('axios');

const app = express();
app.use(bodyParser.json());

const PORT = process.env.PORT || 3000;
const API_KEY = 'f94b34629dd45e28b659165a63fc7595'; // Replace with your OpenWeatherMap API key

// Example endpoint to get weather details
app.post('/getWeather', async (req, res) => {
    const { time } = req.body;
    const location = 'New York'; // You can make this dynamic based on user input
    const date = new Date();
    const formattedTime = `${date.getFullYear()}-${date.getMonth() + 1}-${date.getDate()} ${time}`;

    try {
        const response = await axios.get(`https://api.openweathermap.org/data/2.5/weather?q=${location}&appid=${API_KEY}`);
        const weatherData = response.data;
        // Process weatherData to get details for the specific time
        res.json({
            time: formattedTime,
            weather: weatherData.weather[0].description,
            temperature: weatherData.main.temp
        });
    } catch (error) {
        res.status(500).send('Error fetching weather details');
    }
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
