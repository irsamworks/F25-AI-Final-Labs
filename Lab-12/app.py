# ==========================================
# LAB 12: FLASK WEB APPLICATION
# IRIS SPECIES PREDICTION
# ==========================================

from flask import Flask, render_template, request
import pandas as pd
import joblib

from pathlib import Path

# 1. Initialize Flask Application

app = Flask(__name__)

# 2. Define Project Paths

BASE_DIR = Path(__file__).resolve().parent

MODEL_FILE = BASE_DIR / "models" / "iris_model.joblib"

# 3. Load Saved Machine Learning Model

print("Loading trained Iris model...")

model = joblib.load(MODEL_FILE)

print("Model loaded successfully!")

# 4. Define Feature Names

FEATURES = [
    "SepalLengthCm",
    "SepalWidthCm",
    "PetalLengthCm",
    "PetalWidthCm"
]

# 5. Home Page and Prediction Route

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    error = None

    if request.method == "POST":

        try:
            # Read input values
            values = []

            for feature in FEATURES:

                value = request.form.get(feature, "").strip()

                if not value:
                    raise ValueError("Please fill in all four fields.")

                number = float(value)

                if number < 0:
                    raise ValueError("Measurements cannot be negative.")

                values.append(number)

            # Convert inputs into DataFrame
            input_data = pd.DataFrame(
                [values],
                columns=FEATURES
            )

            # Make prediction
            result = model.predict(input_data)

            prediction = result[0]

        except ValueError as e:
            error = str(e)

        except Exception:
            error = "Something went wrong. Please check your inputs."

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )


# 6. Run Flask Application

if __name__ == "__main__":

    app.run(debug=True)