from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)
pipeline = joblib.load("best_titanic_pipeline.joblib")

FEATURE_COLS = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            pclass_raw = request.form.get("Pclass", "").strip()
            sex_raw = request.form.get("Sex", "").strip().lower()
            age_raw = request.form.get("Age", "").strip()
            sibsp_raw = request.form.get("SibSp", "").strip()
            parch_raw = request.form.get("Parch", "").strip()
            fare_raw = request.form.get("Fare", "").strip()
            embarked_raw = request.form.get("Embarked", "").strip().upper()

            if not all([pclass_raw, sex_raw, age_raw, sibsp_raw, parch_raw, fare_raw, embarked_raw]):
                raise ValueError("All fields are required (missing input is not allowed).")

            pclass = int(pclass_raw)
            if pclass not in (1, 2, 3):
                raise ValueError("Pclass must be 1, 2, or 3.")

            if sex_raw not in ("male", "female"):
                raise ValueError("Sex must be 'male' or 'female'.")

            age = float(age_raw)
            if not (0 <= age <= 120):
                raise ValueError("Age must be between 0 and 120.")

            sibsp = int(sibsp_raw)
            parch = int(parch_raw)
            if sibsp < 0 or parch < 0:
                raise ValueError("SibSp and Parch cannot be negative.")

            fare = float(fare_raw)
            if fare < 0:
                raise ValueError("Fare cannot be negative.")

            if embarked_raw not in ("C", "Q", "S"):
                raise ValueError("Embarked must be C, Q, or S.")

            df_in = pd.DataFrame([{
                "Pclass": pclass,
                "Sex": sex_raw,
                "Age": age,
                "SibSp": sibsp,
                "Parch": parch,
                "Fare": fare,
                "Embarked": embarked_raw,
            }], columns=FEATURE_COLS)

            pred = int(pipeline.predict(df_in)[0])
            label = "Survived (1)" if pred == 1 else "Did Not Survive (0)"
            prediction = f"Model Estimate: {label}"

        except ValueError as e:
            error = f"Invalid input: {e}"
        except Exception:
            error = "Invalid input: please enter valid values in all fields."

    return render_template("index.html", prediction=prediction, error=error)

if __name__ == "__main__":
    app.run(debug=True)