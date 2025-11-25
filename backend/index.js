const express = require('express');
const cors = require('cors');
const { PythonShell } = require('python-shell');
const path = require('path');

const app = express();
app.use(cors());
app.use(express.json());

app.post('/predict', (req, res) => {
    const { year, average_rain_fall_mm_per_year, pesticides_tonnes, avg_temp } = req.body;

    const options = {
        args: [year, average_rain_fall_mm_per_year, pesticides_tonnes, avg_temp]
    };

    const scriptPath = path.join(__dirname, '../ml/predict.py');

    PythonShell.run(scriptPath, options).then(results => {
        res.json({ prediction: results[0] });
    }).catch(err => {
        console.error(err);
        res.status(500).send('Error making prediction');
    });
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
