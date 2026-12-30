# AI Coding Agent Prompt – Lab 12

Create a simple, beginner-friendly, single-page Python Flask web application for an Iris Species Prediction system.

## 1. Dataset Information
- Dataset: Iris Species Dataset
- File: `dataset/Iris_Cleaned.csv`
- Total records: 150
- Target column: `Species`
- Problem type: Multi-class Classification

## 2. Machine Learning Model
Use the already-trained Random Forest Classifier from Lab 11.

- Model file: `models/iris_model.joblib`
- Load the model using Joblib.
- Do not train a new model.
- Load the saved model when the Flask application starts.

## 3. Input Features
The application must accept four numerical input values:

1. Sepal Length (cm) – `SepalLengthCm`
2. Sepal Width (cm) – `SepalWidthCm`
3. Petal Length (cm) – `PetalLengthCm`
4. Petal Width (cm) – `PetalWidthCm`

Maintain exactly this feature order when sending input to the model.

## 4. Web Application Requirements
Use Python Flask to create a single-page application.

The page must contain:
- Application title: Iris Species Prediction
- Four input fields for flower measurements.
- A Predict button.
- A clearly displayed predicted species.
- A simple, clean and user-friendly design.
- A short note explaining that predictions are model estimates.

## 5. Prediction Functionality
When the user submits the form:

1. Read all four input values.
2. Validate that no field is missing.
3. Convert the values into numerical floating-point values.
4. Arrange the values in the correct feature order.
5. Call the saved model's `predict()` method.
6. Display the predicted species.

## 6. Input Validation
The application must handle:
- Empty input fields.
- Non-numeric values.
- Invalid measurements, such as negative values.

Display a helpful error message instead of crashing.

## 7. Technical Requirements
- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML and CSS

Create:
- `app.py`
- `templates/index.html`
- `requirements.txt`

Use appropriate relative paths so the application works from the Lab-12 directory.

## 8. Testing Requirements
The application must support testing with at least:
- Two valid flower measurement examples.
- One invalid