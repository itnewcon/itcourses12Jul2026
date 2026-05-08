from flask import Flask, render_template, request
import pickle
import pandas as pd
from sklearn.metrics import pairwise_distance_argmin

app = Flask(__name__)

model = pickle.load( open("model.pkl", "rb") )
train_data = pickle.load( open("train_data.pkl","rb") )

@app.route("/", methods=["GET", "POST"])
def index():
    cluster = None

    if request.method == "POST":
        study_hours = float(request.form["study_hours"])
        attendance = float(request.form["attendance"])

        input_df = pd.DataFrame({
            "StudyHours":[study_hours],
            "Attendance":[attendance]
        })

        closest_index = pairwise_distance_argmin(
            input_df,
            train_data
        )

        cluster = model.labels_[closest_index[0]]

    return render_template("index.html",cluster=cluster)

if __name__ == "__main__":
    app.run()