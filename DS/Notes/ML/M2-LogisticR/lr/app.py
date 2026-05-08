from flask import Flask, render_template, request
import pickle 
import numpy as np

app = Flask(__name__)

model = pickle.load(open("grade.pkl","rb"))

@app.route("/")  # https://localhost:3000/   https://datascience.com
def home():
    return render_template("index.html")

@app.route("/predict",methods=["POST"])
def predict():
    marks = float(request.form["hours"])
    #attendance = float(request.form["attendance"])

    features = np.array([[marks]])
    prediction = model.predict(features)
    probability = model.predict_proba(features)[0][1]

    if prediction[0] == 1:
        result = f"You Passed"
    else:
        result = f"You Failed"

    return render_template("index.html",
                           prediction_text=result,
                           prob_text=f"Pass Probability:{probability}"
                           )


if __name__ == "__main__":
    app.run(debug=True)


