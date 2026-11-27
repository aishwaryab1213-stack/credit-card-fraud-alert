
import pandas as pd

data = pd.read_csv("data/processed/creditcard_cleaned.csv")

print("\nFIRST FIVE ROWS:")
print(data.head())

print("\nDATASET SHAPE:")
print(data.shape)

print("\nMISSING VALUES:")
print(data.isnull().sum().sum())

print("\nDUPLICATE RECORDS:")
print(data.duplicated().sum())

print("\nCLASS DISTRIBUTION:")
print(data["Class"].value_counts())

print("\nDATASET INSPECTION COMPLETED!")

