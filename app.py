from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Model metrics
mae = 0.568
r2 = 0.998

# Home page
@app.route("/")
def home():
    return render_template(
        "index.html"
    )


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    hours_studied = float(request.form["hours_studied"])

    previous_scores = float(request.form["previous_scores"])

    sleep_hours = float(request.form["sleep_hours"])

    sample_papers_practiced = float(
        request.form["sample_papers_practiced"]
    )

    # SAME ORDER AS TRAINING
    features = np.array([[
        hours_studied,
        previous_scores,
        sleep_hours,
        sample_papers_practiced
    ]])

    prediction = model.predict(features)

    return render_template(
        "index.html",
        prediction_text=f"Predicted Score: {prediction[0]:.2f}",
        mae=mae,
        r2=r2
    )


if __name__ == "__main__":
    app.run(debug=True)