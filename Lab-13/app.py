from flask import Flask, render_template, request
import joblib
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "models" / "titanic_model.joblib")


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            data = {
                "Pclass": [int(request.form["Pclass"])],
                "Sex": [request.form["Sex"]],
                "Age": [float(request.form["Age"])],
                "SibSp": [int(request.form["SibSp"])],
                "Parch": [int(request.form["Parch"])],
                "Fare": [float(request.form["Fare"])],
                "Embarked": [request.form["Embarked"]]
            }

            if any(value[0] < 0 for key, value in data.items()
                   if key in ["Age", "SibSp", "Parch", "Fare"]):
                raise ValueError("Values cannot be negative.")

            if data["Pclass"][0] not in [1, 2, 3]:
                raise ValueError("Class must be 1, 2, or 3.")

            if data["Sex"][0] not in ["male", "female"]:
                raise ValueError("Select male or female.")

            if data["Embarked"][0] not in ["S", "C", "Q"]:
                raise ValueError("Select a valid port.")

            import pandas as pd
            passenger = pd.DataFrame(data)
            result = model.predict(passenger)[0]

            prediction = (
                "Survived" if result == 1 else "Did Not Survive"
            )

        except (ValueError, KeyError):
            error = "Invalid or missing input. Please check all fields."

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)