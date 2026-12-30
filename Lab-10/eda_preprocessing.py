# ==================================================
# LAB 10: MACHINE LEARNING
# DATA EXPLORATION (EDA) AND PREPROCESSING
# ==================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Define Project Paths
BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "dataset" / "raw" / "Iris.csv"
PROCESSED_FILE = BASE_DIR / "dataset" / "processed" / "Iris_Cleaned.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# 2. Load Original Dataset
print("\n========== LOADING DATASET ==========")

df = pd.read_csv(RAW_FILE)

print("Iris dataset loaded successfully!")

# Keep original data unchanged
cleaned_df = df.copy()

# 3. Dataset Shape and Columns
print("\n========== DATASET SHAPE ==========")
print(df.shape)

print("\n========== DATASET COLUMNS ==========")
print(df.columns.tolist())

# 4. Dataset Information
print("\n========== DATASET INFORMATION ==========")
df.info()

# 5. Descriptive Statistics
print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df.describe())

# 6. Categorical Value Counts
print("\n========== SPECIES DISTRIBUTION ==========")
print(df["Species"].value_counts())

# 7. Missing Value Analysis
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 8. Duplicate Analysis
print("\n========== DUPLICATE ANALYSIS ==========")
duplicate_count = df.duplicated().sum()

print("Duplicate rows:", duplicate_count)

# 9. Data Type Analysis
print("\n========== DATA TYPES ==========")
print(df.dtypes)

# 10. Visualization - Species Distribution
plt.figure(figsize=(8, 5))

df["Species"].value_counts().plot(kind="bar")

plt.title("Distribution of Iris Species")
plt.xlabel("Species")
plt.ylabel("Number of Records")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "species_distribution.png")
plt.close()

print("\nSpecies distribution plot saved.")

# 11. Visualization - Feature Histograms
features = [
    "SepalLengthCm",
    "SepalWidthCm",
    "PetalLengthCm",
    "PetalWidthCm"
]

df[features].hist(figsize=(10, 7), bins=15)

plt.suptitle("Distribution of Iris Flower Measurements")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "feature_histograms.png")
plt.close()

print("Feature histogram plots saved.")
# 12. Outlier Detection Using IQR

print("\n========== OUTLIER ANALYSIS ==========")

for column in features:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\nColumn: {column}")
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Number of outliers:", len(outliers))

# Boxplot for feature outlier visualization

plt.figure(figsize=(10, 6))

df[features].boxplot()

plt.title("Boxplot of Iris Features - Outlier Detection")
plt.ylabel("Measurement (cm)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "outlier_boxplot.png")
plt.close()

print("\nOutlier boxplot saved.")

# 12. Record Before Preprocessing
before_rows = len(cleaned_df)

print("\n========== PREPROCESSING ==========")
print("Rows before preprocessing:", before_rows)

# 13. Correct Numeric Data Types
numeric_columns = [
    "Id",
    "SepalLengthCm",
    "SepalWidthCm",
    "PetalLengthCm",
    "PetalWidthCm"
]

for column in numeric_columns:
    cleaned_df[column] = pd.to_numeric(
        cleaned_df[column], errors="coerce"
    )

print("Numeric columns converted to numeric types.")

# 14. Clean Categorical Column
cleaned_df["Species"] = (
    cleaned_df["Species"].astype("string").str.strip()
)

# 15. Remove Exact Duplicate Rows
cleaned_df = cleaned_df.drop_duplicates()

print("Duplicate rows removed:", before_rows - len(cleaned_df))

# 16. Handle Missing Values
# Numeric columns: fill missing values with median.
# Categorical columns: fill missing values with mode.

for column in numeric_columns:
    if cleaned_df[column].isnull().any():
        cleaned_df[column] = cleaned_df[column].fillna(
            cleaned_df[column].median()
        )

if cleaned_df["Species"].isnull().any():
    mode_value = cleaned_df["Species"].mode()

    if not mode_value.empty:
        cleaned_df["Species"] = cleaned_df["Species"].fillna(
            mode_value.iloc[0]
        )

print("Missing-value handling completed.")

# 17. Convert Species to Categorical Type
cleaned_df["Species"] = cleaned_df["Species"].astype("category")

# 18. Separate Features and Target
X = cleaned_df[features]
y = cleaned_df["Species"]

print("\n========== FEATURE AND TARGET SEPARATION ==========")
print("Feature columns:", X.columns.tolist())
print("Target column: Species")
print("Features shape:", X.shape)
print("Target shape:", y.shape)

# 19. Save Processed Dataset
cleaned_df.to_csv(PROCESSED_FILE, index=False)

# 20. Before and After Comparison
after_rows = len(cleaned_df)

print("\n========== BEFORE AND AFTER ==========")
print("Rows before preprocessing:", before_rows)
print("Rows after preprocessing:", after_rows)
print("Columns after preprocessing:", cleaned_df.shape[1])

# 21. Final Validation
print("\n========== FINAL DATASET CHECKS ==========")

print("Remaining missing values:",
      cleaned_df.isnull().sum().sum())

print("Remaining duplicates:",
      cleaned_df.duplicated().sum())

print("Dataset empty:", cleaned_df.empty)

print("Target column exists:", "Species" in cleaned_df.columns)

# 22. Final Data Types
print("\n========== FINAL DATA TYPES ==========")
print(cleaned_df.dtypes)

print("\nProcessed dataset saved successfully!")
print("File location:", PROCESSED_FILE)
print("\nEDA AND PREPROCESSING COMPLETED!")