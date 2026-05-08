from flask import Flask, render_template, request
import pandas as pd
import pickle

# Initialize Flask app
app = Flask(__name__)

# Load trained model & encoders
model = pickle.load(open("model.pkl", "rb"))
label_encoders = pickle.load(open("label_encoders.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""

    if request.method == "POST":
        # Get form values
        age = request.form["age"]
        income = request.form["income"]
        student = request.form["student"]

        # Create DataFrame
        input_df = pd.DataFrame([[age, income, student]],
                                 columns=["Age", "Income", "Student"])

        # Encode input using saved encoders
        for col in input_df.columns:
            le = label_encoders[col]
            input_df[col] = le.transform(input_df[col])

        # Prediction
        result = model.predict(input_df)

        # Decode output
        final_prediction = label_encoders["Buys_Computer"].inverse_transform(result)

        prediction = final_prediction[0]

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
