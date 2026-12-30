# Lab 12: Machine Learning Application – Flask Web App with an AI Agent

## Objective
To convert the trained machine learning model from Lab 11 into a single-page Flask web application that accepts user input and displays predictions.

## Dataset
- Dataset: Iris Species Dataset
- File: `dataset/Iris_Cleaned.csv`
- Target variable: `Species`
- Problem type: Multi-class Classification

## Machine Learning Model
- Algorithm: Random Forest Classifier
- Original training lab: Lab 11
- Model file: `models/iris_model.joblib`
- Model loading: Joblib

The existing trained model from Lab 11 is reused. No new model training is performed.

## Input Features

The application accepts four numerical measurements:

1. SepalLengthCm
2. SepalWidthCm
3. PetalLengthCm
4. PetalWidthCm

The feature order matches the original model training order.

## Technologies Used
- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS

## Application Features
- Single-page web interface.
- Four input fields.
- Predict Species button.
- Displays predicted Iris species.
- Validates missing and non-numeric input.
- Rejects negative measurements.
- Displays helpful error messages.
- Loads the saved model when Flask starts.

## AI Coding Agent
The development prompt is saved in:

`AI_Agent_Prompt.md`

The prompt describes the dataset, target, features, model, interface, validation and testing requirements.

## Testing Results

| Test | Input | Result | Status |
|---|---|---|---|
| Valid Test 1 | 5.1, 3.5, 1.4, 0.2 | Iris-setosa | Passed |
| Valid Test 2 | 6.5, 3.0, 5.2, 2.0 | Iris-virginica | Passed |
| Invalid Test | Negative measurement (-1) | Error displayed | Passed |

All three tests were successfully completed.

## Screenshots
Saved in the `outputs/` folder:

- `valid_test_1.png`
- `valid_test_2.png`
- `invalid_test.png`

## How to Run

Install dependencies:

```bash
python -m pip install -r Lab-12/requirements.txt
```

Run the application from the main repository directory:

```bash
python Lab-12/app.py
```

Open the application in a browser:

`http://127.0.0.1:5000`

## Folder Structure

```text
Lab-12/
│
├── dataset/
│   └── Iris_Cleaned.csv
│
├── models/
│   └── iris_model.joblib
│
├── templates/
│   └── index.html
│
├── outputs/
│   ├── valid_test_1.png
│   ├── valid_test_2.png
│   └── invalid_test.png
│
├── AI_Agent_Prompt.md
├── app.py
├── requirements.txt
├── Lab12_Report.docx
└── README.md
```

## Limitation
The application is a local development prototype. Predictions are model estimates and are not guaranteed outcomes.

## Conclusion
The trained Iris classification model from Lab 11 was successfully integrated into a Flask web application. The application produced predictions for two valid examples and handled an invalid negative measurement without crashing.