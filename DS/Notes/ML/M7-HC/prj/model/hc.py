import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt

import pickle   # save objects to disk and load them later [freeze this object and store in a file ]

df = pd.read_csv("data/students.csv")

X = df[["StudyHours","Attendance"]]

# DENDROGRAM VISUALIZATION
linked = linkage(X, method='ward')

plt.figure(figsize=(8, 5))
dendrogram(linked)
plt.title("Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()

model = AgglomerativeClustering(
    n_clusters=3,    # form 3 clusters  labels 0, 1 and 2
    linkage='ward'   # how clusters are merged, minimizes variance within clusters
)

model.fit(X)   # results are stored internally as : model.labels_
               # no predictions - clustering is unsupervised


pickle.dump(model,open("hc.pkl","wb"))  # saves the trained to model.pkl
pickle.dump(X, open("train_hcdata.pkl","wb")) # wb: write binary, lets you reload the model later without retraining
                                                 # useful for visualization, debugging, re-clustering

print("HC Model Saved")





























