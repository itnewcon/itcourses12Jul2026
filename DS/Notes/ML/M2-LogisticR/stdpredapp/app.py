from flask import Flask, request, render_template
import numpy as np
import pickle

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    study_hours = float(request.form["study_hours"])
    attendance = float(request.form["attendance"])
    
    input_data = np.array([[study_hours, attendance]])
    prediction = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]

    result_text = "Pass 🎉" if prediction == 1 else "Fail ❌"

    return render_template(
        "result.html",
        study_hours=study_hours,
        attendance=attendance,
        result=result_text,
        probability=round(prob*100, 2)
    )

if __name__ == "__main__":
    app.run(debug=True)
