# ==========================================
# LAB 11: MACHINE LEARNING
# DATA SPLITTING, MODEL TRAINING AND EVALUATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

# 1. Project Paths

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "dataset" / "Iris_Cleaned.csv"
MODEL_FILE = BASE_DIR / "models" / "iris_model.joblib"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# 2. Load Dataset

print("\n========== LOADING DATASET ==========")

df = pd.read_csv(DATA_FILE)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# 3. Separate Features and Target

print("\n========== FEATURES AND TARGET ==========")

features = [
    "SepalLengthCm",
    "SepalWidthCm",
    "PetalLengthCm",
    "PetalWidthCm"
]

X = df[features]
y = df["Species"]

print("Features:", X.columns.tolist())
print("Target: Species")
print("X shape:", X.shape)
print("y shape:", y.shape)

# 4. Split Dataset (80/20)

print("\n========== TRAIN TEST SPLIT ==========")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 5. Create Classification Model

print("\n========== MODEL TRAINING ==========")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Random Forest model trained successfully!")

# 6. Make Predictions

print("\n========== MODEL PREDICTIONS ==========")

y_pred = model.predict(X_test)

print("Actual values:")
print(y_test.tolist())

print("\nPredicted values:")
print(y_pred.tolist())

# 7. Evaluate Model

print("\n========== MODEL EVALUATION ==========")

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test, y_pred, average="weighted"
)

recall = recall_score(
    y_test, y_pred, average="weighted"
)

f1 = f1_score(
    y_test, y_pred, average="weighted"
)

print("Accuracy:", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1-Score:", round(f1, 4))

# 8. Classification Report

print("\n========== CLASSIFICATION REPORT ==========")

print(classification_report(y_test, y_pred))

# 9. Confusion Matrix

print("\n========== CONFUSION MATRIX ==========")

cm = confusion_matrix(y_test, y_pred)

print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot(cmap="Blues")

plt.title("Iris Species - Confusion Matrix")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "confusion_matrix.png")
plt.close()

print("Confusion matrix plot saved successfully!")

# 10. Save Trained Model

print("\n========== SAVING MODEL ==========")

joblib.dump(model, MODEL_FILE)

print("Model saved successfully!")
print("Model location:", MODEL_FILE)

# 11. Load Saved Model

print("\n========== LOADING SAVED MODEL ==========")

loaded_model = joblib.load(MODEL_FILE)

print("Saved model loaded successfully!")

# 12. Test Loaded Model

print("\n========== SAVED MODEL TEST ==========")

sample = X_test.iloc[[0]]

sample_prediction = loaded_model.predict(sample)

print("Sample input:")
print(sample)

print("Predicted species:", sample_prediction[0])

print("\nMODEL TEST COMPLETED SUCCESSFULLY!")