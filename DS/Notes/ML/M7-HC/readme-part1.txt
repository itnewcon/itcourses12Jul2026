What is Hierarchical Clustering?
 it groups data step by step like a family tree.

 Intead of deciding clusters upfront (like K-Means)
    starts with every data point as its own clusters.

    gradually merges closest clusters
    
    forms a tree structure (Dendrogram)

    You can decide where to cut the tree to form clusters.

Student Grouping in a college.  
    students:
        study hours
        attendance

        HC :
            groups very similar students first
            slowly merges similar groups
            No need to specify k initially
    
        Types ?
            1. Agglomerative
                Bottom-up
                Each point -> itw own cluster
                Merge intul one cluster remains
            2. Divisve
                Top-down
                One big cluster -> Split into smaller ones
            
            In projects we use Agglomerative

    Hierarchical Clustering
        Customer segmentation
        Document grouping
        Bioinformatics
        Image segmentation
        Recommendation preprocessing

students.csv
StudyHours,Attendance
1,40
2,45
3,50
4,60
5,65
6,70
7,75
8,80
9,85
10,90

pip install flask pandas numpy scikit-learn sckipy matplotlib gunicorn

Train model
Save cluster labels logic
Use same parameters during prediction


model.py

import pandas as pd
from sklearn.cluster import AgglomerativeClustering
import pickle

df = pd.read_csv("../data/students.csv")
X = df[['StudyHours','Attendance']]

model = AgglomerativeClustering( n_clusters=3, linkage='ward')

model.fit(X)

pickle.dump(model, open("../model.pkl","wb"))
pickle.dump(X,open("../train_data.pkl","wb"))

print("HC model saved")



you are not sure about the dataset and model accuracy
train test split - once you are sure

for production you remove train test split