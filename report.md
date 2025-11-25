# Technical Report: Crop Yield Prediction

## 1. Problem Definition

The goal of this project is to predict crop yield based on environmental factors. This is a crucial problem in precision agriculture, as accurate yield predictions can help farmers make informed decisions about resource allocation, harvesting, and storage. By providing a tool to forecast crop yields, we can help optimize agricultural practices, reduce waste, and improve food security.

## 2. Data Preparation

### Data Source

The dataset used for this project was obtained from a public GitHub repository, which sourced the data from the Food and Agriculture Organization (FAO) and the World Bank. The dataset contains information on crop yields, weather conditions, and pesticide usage for various countries and crops.

### Exploratory Data Analysis (EDA)

An initial exploratory data analysis was conducted to understand the dataset's structure and characteristics. The EDA involved:
-   **Summary Statistics:** Calculating the mean, median, and standard deviation of the numerical features.
-   **Data Visualization:** Creating histograms and a correlation matrix to visualize the data's distribution and the relationships between features.

The EDA revealed that the dataset was clean and complete, with no missing values. The correlation matrix showed that there were moderate correlations between the target variable (crop yield) and the input features.

## 3. Model Implementation

### Model Selection

A Random Forest Regressor was chosen as the machine learning model for this project. This model is well-suited for this type of problem due to its ability to handle non-linear relationships and its robustness to outliers.

### Model Training and Evaluation

The model was trained on 80% of the data and evaluated on the remaining 20%. The features were scaled using a `StandardScaler` to ensure that all features had a similar scale. The model's performance was evaluated using the Mean Squared Error (MSE) metric. The trained model achieved a low MSE, indicating that it was able to make accurate predictions.

The trained model and scaler were saved to disk using `joblib` for later use in the backend.

## 4. Deployment Process

The trained machine learning model was deployed as a web application with the following components:

### Backend

A Node.js server was created using the Express.js framework. The server exposes a single API endpoint (`/predict`) that accepts a POST request with the input data. The server then uses the `python-shell` library to execute a Python script that loads the trained model and makes a prediction. The prediction is then returned to the client as a JSON response.

### Frontend

A React application was created to provide a user-friendly interface for the prediction model. The application features a simple form where users can input the required data. When the form is submitted, the application sends a request to the backend API and displays the prediction to the user.
