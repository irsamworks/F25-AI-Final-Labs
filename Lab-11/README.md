# Lab 11: Machine Learning – Data Splitting, Model Training and Evaluation

## Objective
To split a dataset into training and testing sets, train a machine learning classification model, evaluate its performance, and save and reload the trained model.

## Dataset
- Dataset: Iris Species Dataset
- Source: Kaggle
- Dataset file: `Iris_Cleaned.csv`
- Total records: 150
- Target variable: `Species`
- Problem type: Multi-class Classification

## Features
The model uses four input features:
- SepalLengthCm
- SepalWidthCm
- PetalLengthCm
- PetalWidthCm

The target variable is `Species`.

## Train-Test Split
The dataset was divided using `train_test_split()`:
- Training data: 80% (120 records)
- Testing data: 20% (30 records)
- Random state: 42
- Stratification: Enabled

## Machine Learning Model
**Random Forest Classifier**

Parameters:
- n_estimators = 100
- random_state = 42

The model was trained using the training dataset and used to predict species on the testing dataset.

## Evaluation Results

| Metric | Score |
|---|---:|
| Accuracy | 0.9000 |
| Precision (Weighted) | 0.9024 |
| Recall (Weighted) | 0.9000 |
| F1-Score (Weighted) | 0.8997 |

### Classification Results

| Species | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Iris-setosa | 1.00 | 1.00 | 1.00 |
| Iris-versicolor | 0.82 | 0.90 | 0.86 |
| Iris-virginica | 0.89 | 0.80 | 0.84 |

### Confusion Matrix

```text
[[10  0  0]
 [ 0  9  1]
 [ 0  2  8]]
```

The model correctly classified 27 out of 30 test records, achieving 90% accuracy.

## Model Saving and Reloading
The trained model was saved using Joblib:

`models/iris_model.joblib`

The saved model was successfully loaded again and tested on a sample input.

## Limitation and Future Improvement
The test dataset contains only 30 records, so evaluation results may vary with a different split. Future improvement could include stratified cross-validation and comparison with other classification algorithms.

## How to Run

From the main repository directory, run:

```bash
python Lab-11/model_training.py
```

## Folder Structure

```text
Lab-11/
│
├── dataset/
│   └── Iris_Cleaned.csv
│
├── models/
│   └── iris_model.joblib
│
├── outputs/
│   └── confusion_matrix.png
│
├── model_training.py
├── Lab11_Report.docx
└── README.md
```

## Conclusion
The Iris dataset was successfully divided into training and testing sets. A Random Forest Classifier was trained and evaluated using classification metrics. The model achieved 90% accuracy, and the trained model was successfully saved and reloaded using Joblib.