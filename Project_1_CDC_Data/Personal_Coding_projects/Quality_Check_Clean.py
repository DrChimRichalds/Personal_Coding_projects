

import pandas as pd 
import numpy as np

CDC_results = pd.read_csv("cdc_results.csv")
CDC_results_to_df = pd.DataFrame(CDC_results)
#CDC_results_to_df.info()

### Check quality of the data, and clean it up if necessary

# Dataset overview
print("Dataset dimensions:", CDC_results_to_df.shape)

# Number of rows and columns
print("Rows:", CDC_results_to_df.shape[0])
print("Columns:", CDC_results_to_df.shape[1])

# Column names
print(CDC_results_to_df.columns.tolist())

# Data types and non-null counts
CDC_results_to_df.info()

# Summary statistics
print(CDC_results_to_df.describe(include="all"))


# Count missing values in each column
missing_values = CDC_results_to_df.isnull().sum()

# Calculate percentage of missing values
missing_percent = (
    CDC_results_to_df.isnull().mean() * 100
)

# Combine into a DataFrame
missing_summary = pd.DataFrame({
    "Missing_Count": missing_values,
    "Missing_Percent": missing_percent
})

# Sort from highest to lowest missingness
missing_summary = missing_summary.sort_values(
    by="Missing_Percent",
    ascending=False
)

print(missing_summary)
