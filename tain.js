const express = require('express');
const axios = require('axios');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.json());

const PORT = process.env.PORT || 3000;
const RAPIDAPI_HOST = 'indianrailways.p.rapidapi.com';
const RAPIDAPI_KEY = '89502ff331mshd77d3b1b518b9d4p16ce37jsnaaf63c0fa5f2';

// Endpoint to list train services of the last 7 days
app.post('/listTrains', async (req, res) => {
    try {
        const response = await axios.get(`https://${RAPIDAPI_HOST}/last7days`, {
            headers: {
                'x-rapidapi-host': RAPIDAPI_HOST,
                'x-rapidapi-key': RAPIDAPI_KEY
            }
        });
        res.json(response.data);
    } catch (error) {
        console.error('Error fetching train services:', error);
        res.status(500).send('Error fetching train services');
    }
});

// Endpoint to get train details based on user input
app.post('/trainDetails', async (req, res) => {
    const { train_name } = req.body;
    try {
        const response = await axios.get(`https://${RAPIDAPI_HOST}/trainDetails`, {
            params: { name: train_name },
            headers: {
                'x-rapidapi-host': RAPIDAPI_HOST,
                'x-rapidapi-key': RAPIDAPI_KEY
            }
        });
        res.json(response.data);
    } catch (error) {
        console.error('Error fetching train details:', error);
        res.status(500).send('Error fetching train details');
    }
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
