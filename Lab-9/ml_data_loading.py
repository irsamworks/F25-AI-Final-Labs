# ==========================================
# LAB 9: MACHINE LEARNING
# DATA GATHERING AND DATA LOADING
# ==========================================

import pandas as pd
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)

# 1. Dataset Source
print("Dataset: Iris Species")
print("Source: Kaggle - Iris Species Dataset")

# 2. Load CSV Dataset
df = pd.read_csv("Lab-9/dataset/Iris.csv")

# 3. Display First Five Rows
print("\n========== FIRST FIVE ROWS ==========")
print(df.head())

# 4. Display Last Five Rows
print("\n========== LAST FIVE ROWS ==========")
print(df.tail())

# 5. Display Dataset Shape
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# 6. Display Column Names
print("\n========== DATASET COLUMNS ==========")
print(df.columns)

# 7. Identify Prediction Target
target = "Species"

print("\n========== PREDICTION TARGET ==========")
print("Target Column:", target)

# 8. Identify Input Features
features = [
    column for column in df.columns
    if column not in ["Id", target]
]

print("\n========== INPUT FEATURES ==========")
print(features)

# 9. Dataset Information
print("\n========== DATASET INFORMATION ==========")
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])
# 10. Basic Dataset Checks
print("\n========== DATASET CHECKS ==========")

if df.empty:
    print("Error: Dataset is empty.")
elif target not in df.columns:
    print("Error: Target column is missing.")
else:
    print("Dataset is not empty.")
    print("Target column exists.")
    print("Missing values:", df.isnull().sum().sum())

print("\nDataset loaded successfully!")
