# Lab 10: Machine Learning – Data Exploration (EDA) and Pre-Processing

## Objective
To perform Exploratory Data Analysis (EDA) and basic preprocessing on the Iris Species dataset used in Lab 9.

## Dataset
- **Name:** Iris Species Dataset
- **Source:** Kaggle
- **URL:** https://www.kaggle.com/datasets/uciml/iris
- **Records:** 150
- **Columns:** 6
- **Target:** Species

## Dataset Features
- Id
- SepalLengthCm
- SepalWidthCm
- PetalLengthCm
- PetalWidthCm
- Species

## EDA Performed
1. Loaded and inspected the dataset using pandas.
2. Displayed dataset shape, columns, and information.
3. Generated descriptive statistics.
4. Analyzed species distribution.
5. Checked missing values and duplicate records.
6. Examined data types.
7. Generated species distribution and feature histogram plots.
8. Detected potential outliers using the IQR method.

## Preprocessing
- Preserved the original dataset.
- Created a separate cleaned copy.
- Converted numeric columns to numeric data types.
- Removed unnecessary whitespace from Species values.
- Converted Species to categorical type.
- Checked and removed exact duplicate rows.
- Applied median/mode imputation logic where missing values exist.
- Separated four input features and the target variable.
- Saved the processed dataset separately.

## EDA Findings
- Original dataset: 150 rows and 6 columns.
- Missing values: 0.
- Duplicate rows: 0.
- Species distribution: 50 records per species.
- Potential outliers: 4 in SepalWidthCm.
- No potential outliers detected in the other three measurement columns.

The four potential SepalWidthCm outliers were retained because they may represent valid measurements.

## Before and After
| Description | Result |
|---|---:|
| Rows before preprocessing | 150 |
| Rows after preprocessing | 150 |
| Missing values after preprocessing | 0 |
| Duplicate rows after preprocessing | 0 |

## Project Structure
```text
Lab-10/
│
├── dataset/
│   ├── raw/
│   │   └── Iris.csv
│   │
│   └── processed/
│       └── Iris_Cleaned.csv
│
├── outputs/
│   ├── species_distribution.png
│   ├── feature_histograms.png
│   └── outlier_boxplot.png
│
├── eda_preprocessing.py
├── Lab10_Report.docx
└── README.md
```

## How to Run
Install the required libraries:

```bash
python -m pip install pandas matplotlib
```

Run the program from the repository root:

```bash
python Lab-10/eda_preprocessing.py
```

## Conclusion
The Iris dataset was successfully explored and preprocessed. The original dataset was preserved, and a separate processed CSV was generated. EDA and outlier analysis were completed successfully.