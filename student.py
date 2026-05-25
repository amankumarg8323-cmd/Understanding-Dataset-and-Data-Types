import pandas as pd

# LOAD DATASET

# CSV file load karo
df = pd.read_csv("data.csv")

# Agar Excel file ho:
# df = pd.read_excel("data.xlsx")

# BASIC DATA OVERVIEW

print("\n FIRST 5 ROWS")
print(df.head())

print("\n LAST 5 ROWS")
print(df.tail())

# SHAPE & DIMENSIONS

print("\n SHAPE OF DATASET")
print(df.shape)

print("\n ROWS:", df.shape[0])
print(" COLUMNS:", df.shape[1])

# DATA TYPES

print("\n DATA TYPES")
print(df.dtypes)

# DATASET INFO

print("\n DATASET INFO")
print(df.info())

# STATISTICAL SUMMARY

print("\n DESCRIBE FUNCTION")
print(df.describe())

# MISSING VALUES

print("\n MISSING VALUES")
print(df.isnull().sum())

# NUMERICAL COLUMNS
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns
print("\n NUMERICAL COLUMNS")
print(numerical_cols)

# CATEGORICAL COLUMNS
categorical_cols = df.select_dtypes(include=['object']).columns

print("\n CATEGORICAL COLUMNS")
print(categorical_cols)

# UNIQUE VALUES

print("\n UNIQUE VALUES IN CATEGORICAL COLUMNS")

for col in categorical_cols:
    print(f"\nColumn Name: {col}")
    print(df[col].unique())

# TOTAL UNIQUE VALUES
print("\n TOTAL UNIQUE VALUES")

for col in categorical_cols:
    print(f"{col}: {df[col].nunique()}")

print("\n TASK COMPLETED SUCCESSFULLY")
