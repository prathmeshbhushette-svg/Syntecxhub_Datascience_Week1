...import pandas as pd
... 
... # Load the file
... df = pd.read_csv('your_data.csv')
... 
... # Inspect the data
... print(df.head())     # Shows first 5 rows
... print(df.info())     # Shows data types and missing values
... # Basic math on your columns
... print(df.describe()) # Shows mean, median, min, max for all numbers
... # Example: Filter rows where a column value is greater than 50
... filtered_df = df[df['your_column_name'] > 50]
... 
... # Save the result
...filtered_df.to_csv('filtered_results.csv', index=False)
...# This removes any empty/NaN rows so your analysis is clean
...df = df.dropna()