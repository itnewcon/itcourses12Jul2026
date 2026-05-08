from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("loan_model.pkl","rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict",methods=["Post"])
def predict():
    income = float(request.form["income"])
    credit = float(request.form['credit'])

    features = np.array([[income,credit]])
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    result = "Loan Approved" if prediction == 1 else "Loan Rejected"

    return render_template("index.html",
                            prediction_text=result, 
                            prob_text=f"Approval Probability: {probability:.2f}")

if __name__=="__main__":
    app.run(debug=True)