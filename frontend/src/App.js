import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
    const [formData, setFormData] = useState({
        year: '',
        average_rain_fall_mm_per_year: '',
        pesticides_tonnes: '',
        avg_temp: ''
    });
    const [prediction, setPrediction] = useState('');

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const res = await axios.post('http://localhost:5000/predict', formData);
            const predictionInHg = parseFloat(res.data.prediction);
            const predictionInKg = predictionInHg / 10;
            setPrediction(predictionInKg.toFixed(3));
        } catch (error) {
            console.error('Error making prediction', error);
        }
    };

    return (
        <div className="App">
            <header className="App-header">
                <h1>Crop Yield Prediction</h1>
                <form onSubmit={handleSubmit}>
                    <input type="number" name="year" placeholder="Year" onChange={handleChange} required />
                    <input type="number" name="average_rain_fall_mm_per_year" placeholder="Average Rainfall (mm/year)" onChange={handleChange} required />
                    <input type="number" name="pesticides_tonnes" placeholder="Pesticides (tonnes)" onChange={handleChange} required />
                    <input type="number" name="avg_temp" placeholder="Average Temperature (°C)" onChange={handleChange} required />
                    <button type="submit">Predict</button>
                </form>
                {prediction && <h2>Predicted Yield: {prediction} kg/ha (kilograms per hectare)</h2>}
            </header>
        </div>
    );
}

export default App;
