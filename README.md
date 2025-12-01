# Crop Yield Prediction App

This project predicts crop yield based on environmental factors using a Random Forest model.

## Prerequisites

- Python 3.x
- Node.js and npm

## Setup Instructions

### 1. Train the Machine Learning Model

Before running the application, you need to train the model and generate the necessary artifacts (`model.joblib` and `scaler.joblib`).

```bash
# Install Python dependencies
pip install -r ml/requirements.txt

# Train the model
python ml/train.py
```

### 2. Setup and Run the Backend

The backend is an Express server that interfaces with the Python model.

```bash
cd backend
npm install
node index.js
```

The server will start on `http://localhost:5000`.

### 3. Setup and Run the Frontend

The frontend is a React application.

```bash
cd frontend
npm install
npm start
```

The application will open in your browser at `http://localhost:3000`.

## Automated Setup

You can also run the provided `setup.sh` script to install all dependencies and train the model automatically:

```bash
chmod +x setup.sh
./setup.sh
```

## Troubleshooting

- **Error: "No such file or directory: .../model.joblib"**: This means you haven't trained the model yet. Run `python ml/train.py` or use the `setup.sh` script.
- **Backend errors**: Ensure you have installed the python dependencies (`pip install -r ml/requirements.txt`).
