#!/bin/bash

# Exit on error
set -e

echo "Installing Python dependencies..."
pip install -r ml/requirements.txt

echo "Training model..."
python3 ml/train.py

echo "Installing Backend dependencies..."
cd backend
npm install

echo "Installing Frontend dependencies..."
cd ../frontend
npm install

echo "Setup complete!"
echo "To start the backend: cd backend && node index.js"
echo "To start the frontend: cd frontend && npm start"
