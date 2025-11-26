import joblib
import sys
import numpy as np
import os

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Construct the absolute paths to the model and scaler files
model_path = os.path.join(script_dir, 'model.joblib')
scaler_path = os.path.join(script_dir, 'scaler.joblib')

# Load the trained model and scaler
model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

# Get the input data from command line arguments
year = float(sys.argv[1])
average_rain_fall_mm_per_year = float(sys.argv[2])
pesticides_tonnes = float(sys.argv[3])
avg_temp = float(sys.argv[4])

# Create a numpy array from the input data
input_data = np.array([[year, average_rain_fall_mm_per_year, pesticides_tonnes, avg_temp]])

# Scale the input data
input_data_scaled = scaler.transform(input_data)

# Make a prediction
prediction = model.predict(input_data_scaled)

# Print the prediction
print(prediction[0])
