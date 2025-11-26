import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset and set the first column as the index
df = pd.read_csv('ml/data/yield_df.csv', index_col=0)

# Display the first few rows of the dataframe
print(df.head())

# Display summary statistics
print(df.describe())

# Display information about the dataframe, including data types and null values
print(df.info())

# Select only numerical columns for the correlation matrix
numerical_df = df.select_dtypes(include=['float64', 'int64'])

# Plot a correlation matrix
plt.figure(figsize=(12, 10))
sns.heatmap(numerical_df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Matrix')
plt.savefig('ml/correlation_matrix.png')

# Plot histograms for each numerical feature
numerical_df.hist(bins=15, figsize=(15, 10))
plt.suptitle('Histograms of Numerical Features')
plt.savefig('ml/histograms.png')
