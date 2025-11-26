import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error
import joblib

# Load the dataset
df = pd.read_csv('ml/data/yield_df.csv', index_col=0)

# Drop non-numeric columns for simplicity
df = df.drop(['Area', 'Item'], axis=1)

# Define features (X) and target (y)
X = df.drop('hg/ha_yield', axis=1)
y = df['hg/ha_yield']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale the features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Initialize and train the Random Forest Regressor model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test_scaled)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
print(f'Mean Squared Error: {mse}')

# Save the trained model and scaler
joblib.dump(model, 'ml/model.joblib')
joblib.dump(scaler, 'ml/scaler.joblib')

print("Model and scaler saved successfully.")
