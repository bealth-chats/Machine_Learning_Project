# Crop Yield Prediction Application

This application predicts crop yield based on environmental factors like weather and pesticide use. You can enter these details into a simple web form and get an instant prediction.

## How to Run the Application

Follow these steps to get the application running on your computer.

### Step 1: Prerequisites

Before you start, you'll need to have two pieces of software installed on your computer:

*   **Node.js:** This is a program that helps run the web application. You can download it from [the official Node.js website](https://nodejs.org/).
*   **Python:** This is the programming language used for the prediction model. You can download it from [the official Python website](https://www.python.org/).

### Step 2: Install Dependencies

This is a one-time setup to download all the necessary code libraries for the application.

1.  **Open your computer's terminal (also known as a command prompt or command line).**
2.  **Install the Python libraries:**
    ```bash
    pip install -r ml/requirements.txt
    ```
3.  **Install the backend libraries:**
    ```bash
    cd backend
    npm install
    cd ..
    ```
4.  **Install the frontend libraries:**
    ```bash
    cd frontend
    npm install
    cd ..
    ```

### Step 3: Run the Application

You'll need to have two terminals open for this step.

**In your first terminal:**

1.  **Start the backend server:**
    ```bash
    cd backend
    node index.js
    ```
    You should see a message that says `Server is running on port 5000`.

**In your second terminal:**

1.  **Start the frontend application:**
    ```bash
    cd frontend
    npm start
    ```
    This should automatically open a new tab in your web browser with the application running. If it doesn't, you can open your browser and go to `http://localhost:3000`.

### Step 4: Use the Application

Now you can use the application!

1.  Fill in the form with the required information (Year, Average Rainfall, Pesticides, and Average Temperature).
2.  Click the "Predict" button.
3.  The predicted crop yield will appear below the form.

## Stopping the Application

To stop the application, go to each of your two terminal windows and press `Ctrl + C` on your keyboard.
