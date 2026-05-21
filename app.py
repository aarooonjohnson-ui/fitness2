from flask import Flask, render_template, request
import numpy as np
import joblib
import os

from utils import workout_plan, diet_plan, best_exercises

app = Flask(__name__)

# Check model exists
if not os.path.exists("model.pkl"):
    raise FileNotFoundError("model.pkl not found")

print("model:", os.path.getsize("model.pkl"))

# Load only model
model = joblib.load("model.pkl")
model_expected_features = getattr(model, "n_features_in_", None)
if model_expected_features != 6:
    print(
        f"Warning: loaded model expects {model_expected_features} features, "
        "but app inputs provide 6. The model.pkl file is incompatible with the current form. "
        "Using formula-based calorie estimation instead."
    )
    model = None


def estimate_calories(age, weight, heart_rate, duration):
    # Estimate calories burned from age, weight, heart rate, and duration.
    # This is a fallback when the loaded model is incompatible.
    return ((0.6309 * heart_rate + 0.1988 * weight + 0.2017 * age - 55.0969) * duration) / 4.184


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    age = float(request.form["age"])
    weight = float(request.form["weight"])
    height = float(request.form["height"])
    duration = float(request.form["duration"])
    heart_rate = float(request.form["heart_rate"])
    goal = request.form.get("goal", "General")

    if height > 10:
        height = height / 100.0

    bmi = weight / (height * height)

    features = np.array([[
        age,
        weight,
        height,
        duration,
        heart_rate,
        bmi
    ]])

    if model is not None:
        prediction = model.predict(features)[0]
    else:
        prediction = estimate_calories(age, weight, heart_rate, duration)

    workouts = workout_plan(prediction, goal)
    diets = diet_plan(prediction)
    exercises = best_exercises(prediction, bmi, goal)

    return render_template(
        "result.html",
        calories=round(prediction, 2),
        bmi=round(bmi, 2),
        goal=goal,
        workouts=workouts,
        diets=diets,
        exercises=exercises
    )


if __name__ == "__main__":
    app.run(debug=True)