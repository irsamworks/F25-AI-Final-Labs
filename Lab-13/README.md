# Lab 13 – Titanic Survival Prediction

## Project Overview
This project predicts whether a Titanic passenger survived using Machine Learning and Flask.

## Dataset
- Source: Kaggle Titanic Competition
- Records: 891 passengers
- Features: Pclass, Sex, Age, SibSp, Parch, Fare, Embarked
- Target: Survived (0 = No, 1 = Yes)

## Data Preprocessing
- Missing numerical values: Median imputation.
- Missing categorical values: Most frequent imputation.
- Categorical encoding: One-Hot Encoding.
- Feature scaling: StandardScaler.
- Train-test split: 80/20.
- Random state: 42.

## Machine Learning Models

| Model | Accuracy |
|---|---:|
| Logistic Regression | 80.45% |
| Decision Tree | 81.56% |
| Random Forest | 81.56% |
| SVM | 81.56% |

Selected Model: Decision Tree

Accuracy: 81.56%

The Decision Tree pipeline is saved as `models/titanic_model.joblib`.

## Flask Application
The application accepts seven passenger details and predicts survival.

### Test Results
1. First