import pandas as pd
import numpy as np

print("### 1. Creation and Indexing ###")
# A pandas.Series is a one-dimensional labeled array.

# Use Case: Storing 1D data with custom labels (like a dictionary but more powerful)

# 1. Creating from a list with a custom index
sales_data = pd.Series([150, 200, 350, 90], index=['Q1', 'Q2', 'Q3', 'Q4'])
print("--- Series from List ---")
print(sales_data)
print("\n" + "="*40 + "\n")

# 2. Creating from a dictionary (keys become the index)
employee_ages = pd.Series({'Alice': 28, 'Bob': 34, 'Charlie': 25, 'David': 42})
print("--- Series from Dictionary ---")
print(employee_ages)
print("\n" + "="*40 + "\n")

# 3. Accessing elements
print("--- Indexing ---")
print(f"Sales in Q2: {sales_data['Q2']}")       # Label-based indexing
print(f"First employee's age: {employee_ages.iloc[0]}") # Positional indexing (iloc)
print("\n" + "="*40 + "\n")


print("### 2. Vectorized Operations and Data Alignment ###")
# Perform math on Series objects without writing loops.
# Pandas automatically aligns data by index labels.

# Use Case: Financial calculations, element-wise math

revenue = pd.Series({'Apples': 400, 'Bananas': 300, 'Oranges': 150})
expenses = pd.Series({'Apples': 200, 'Bananas': 150, 'Oranges': 100, 'Grapes': 50})

# Vectorized Math (e.g., calculating profit)
profit = revenue - expenses

print("--- Profit Calculation (Notice the alignment and NaN) ---")
print(profit)
print("\n" + "="*40 + "\n")

# 'Grapes' results in NaN (Not a Number) because it doesn't exist in `revenue`.
# We can handle this using the .sub() method with a fill_value:
profit_clean = revenue.sub(expenses, fill_value=0)
print("--- Profit Calculation (Handling missing keys) ---")
print(profit_clean)
print("\n" + "="*40 + "\n")


print("### 3. Handling Missing Data ###")
# Series objects have built-in methods to manage missing values.

# Use Case: Data cleaning and preprocessing

temperatures = pd.Series([72.5, 74.1, np.nan, 71.8, np.nan, 75.2])

print("--- Original Data with Missing Values ---")
print(temperatures)
print("\n" + "="*40 + "\n")

print("--- Checking for Missing Values (returns a boolean Series) ---")
print(temperatures.isna())
print("\n" + "="*40 + "\n")

print("--- Dropping Missing Values ---")
print(temperatures.dropna())
print("\n" + "="*40 + "\n")

print("--- Filling Missing Values (e.g., with the mean) ---")
mean_temp = temperatures.mean()
print(temperatures.fillna(mean_temp))
print("\n" + "="*40 + "\n")


print("### 4. Filtering and Boolean Indexing ###")
# Extract subsets of data based on conditional logic.

# Use Case: Selecting data that meets specific criteria

test_scores = pd.Series([85, 92, 78, 90, 65, 88, 72, 95])

print("--- All Scores ---")
print(test_scores)
print("\n" + "="*40 + "\n")

# Create a boolean mask and apply it
passing_scores = test_scores[test_scores >= 80]
print("--- Passing Scores (>= 80) ---")
print(passing_scores)
print("\n" + "="*40 + "\n")

# Multiple conditions (use & for AND, | for OR)
# Note: Parentheses are required around each condition
a_grades = test_scores[(test_scores >= 90) & (test_scores <= 100)]
print("--- 'A' Grades (90-100) ---")
print(a_grades)
print("\n" + "="*40 + "\n")


print("### 5. Time Series Capabilities ###")
# Pandas has robust features for working with time-stamped data.

# Use Case: Tracking metrics over time
dates = pd.date_range(start='2023-01-01', periods=10, freq='D')
stock_prices = pd.Series(np.random.normal(100, 5, 10), index=dates)

print("--- Daily Stock Prices ---")
print(stock_prices)
print("\n" + "="*40 + "\n")

print("--- Prices from Jan 5th Onward (Slicing by date) ---")
print(stock_prices['2023-01-05':])
print("\n" + "="*40 + "\n")

print("--- Automatic Descriptive Statistics ---")
print(stock_prices.describe())
print("\n" + "="*40 + "\n")