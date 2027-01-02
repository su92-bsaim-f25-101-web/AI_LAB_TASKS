from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load("titanic_model.joblib")

FEATURE_COLS = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            pclass = int(request.form.get("Pclass", ""))
            sex = int(request.form.get("Sex", ""))
            age = float(request.form.get("Age", ""))
            sibsp = int(request.form.get("SibSp", ""))
            parch = int(request.form.get("Parch", ""))
            fare = float(request.form.get("Fare", ""))
            embarked = int(request.form.get("Embarked", ""))

            if pclass not in (1, 2, 3):
                raise ValueError("Pclass must be 1, 2, or 3.")
            if sex not in (0, 1):
                raise ValueError("Sex must be 0 or 1.")
            if not (0 <= age <= 120):
                raise ValueError("Age must be between 0 and 120.")
            if sibsp < 0 or parch < 0:
                raise ValueError("SibSp and Parch cannot be negative.")
            if fare < 0:
                raise ValueError("Fare cannot be negative.")
            if embarked not in (0, 1, 2):
                raise ValueError("Embarked must be 0, 1, or 2.")

            df_input = pd.DataFrame([{
                "Pclass": pclass,
                "Sex": sex,
                "Age": age,
                "SibSp": sibsp,
                "Parch": parch,
                "Fare": fare,
                "Embarked": embarked,
            }], columns=FEATURE_COLS)

            pred = int(model.predict(df_input)[0])
            label = "Survived (1)" if pred == 1 else "Did Not Survive (0)"
            prediction = f"Model Estimate: {label}"

        except ValueError as e:
            error = f"Invalid input: {e}"
        except Exception:
            error = "Invalid input: please enter valid numeric values in all fields."

    return render_template("index.html", prediction=prediction, error=error)

if __name__ == "__main__":
    app.run(debug=True)