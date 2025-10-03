import pandas as pd

# Load data
df = pd.read_csv("metadata.csv")

# Explore
print("Shape:", df.shape)
print(df.info())
print(df.head())

# Check missing values
print(df.isnull().sum().sort_values(ascending=False))
