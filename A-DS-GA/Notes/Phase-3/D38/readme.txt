K-Means

Learning Objectives
    Understand centroids in K-Means
    Learn how K-Means creates clusters
    Understand Elbow Method
    Learn Silhouette Score
    Find optimal K value
    Visualize clusters
    Build customer segmentation solution

We learned:
    What is Unsupervised Learning
    Clustering basics
    Introduction to K-Means

Today we go deeper into:
    K-Means Clustering

    How many clusters should we create ?

    Too few clusters: Poor Grouping
    Too many clusters: Over-segmentation

What is a Centroid?
    A centroid is the center point of cluster

    Cluster A

    (20,30)
    (21,32)
    (22,31)

    Center Point = Centroid

    K-Means works by:
        Create centroids
        Assign nearest points
        Move centroids
        Repeat until stable

    K-Means Workflow
        Choose K
            Create Centroids
                Assign Points
                    Update Centroids
                        Repeat

    What is Elbow Method ?
        Problem:
            How to select K?
            Elbow Method

        We Calculate:
            WCSS = Within cluster Sum of Squares

        Lower WCSS:
            Better Clusters

        But after some point:
            improvement becomes smaller

        that point looks like:
            Elbow shape

        Choose that K

    
    What is Silhouette Score?
        Silhouette Score measures:

        How good clusters are
        Range -1 to +1

        Interpretation:
            Near +1         Good Clusters
            Near 0          Overlapping
            Near -1         Poor clustering

        High Silhouette Score:
            Better cluster separation

    Hands-On Practical - Create Dataset
        Create File:
            kmeans_clustering.py

    import pandas as pd

    data = {
        "Age":[20,22,25,27,30,35,40,45,50],
        "Income":[20000,25000,30000,
                32000,45000,
                60000,70000,
                85000,95000]
    }

    df = pd.DataFrame(data)
    print(df)

    from sklearn.cluster import KMeans

    X = df[["Age","Income"]]

    model = KMeans(
        n_clusters=3,
        random_state=42
    )

    df["Cluster"] = model.fit_predict(X)

    print(df)


    # Practical 3 - Elbow Method
    import matplotlib.pyplot as plt

    wcss = []

    for k in range(1,11):

        model = KMeans(
            n_clusters=k,
            random_state=42
        )

        model.fit(X)

        wcss.append(model.inertia_)

    plt.plot(range(1,11), wcss)
    plt.xlabel("Number of Clusters")
    plt.ylabel("WCSS")

    plt.title("Elbow Method")
    plt.show()


        |
         |
          |
           |
             +
               - - - - - - 



    # Practical 4 - Silhouette Score
    from sklearn.metrics import silhouette_score
    score = silhouette_score(
        X,
        df["Cluster"]
    )

    print("Silhouette Score:")
    print(score)

    +0.72 meaning strong clustering quality


    # Practical 5 - Visualize Charts
    plt.scatter(
        df["Age"],
        df["Income"],
        c=df["Cluster"]
    )

    plt.xlabel("Age")
    plt.ylabel("Income")
    plt.title("Customer Segmentation")

    plt.show()
















