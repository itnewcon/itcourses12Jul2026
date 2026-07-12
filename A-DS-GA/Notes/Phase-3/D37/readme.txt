Unsupervised Learning 

Understand Unsupervised Learning
Learn difference between clustering and Classification
Understand distance based clustering
Learn where clustering is used in industry
Apply K-Means clustering
Build customer segmentation model


We have learned,
    Regression
    Classification
    Model Evaluation
    Feature Engineering
    Imbalanced Data Handling

In supervised learning:
    We already know answers

    Example: Spam / Not Spam

But sometimes:
    We have data but No labels, no categories, no target variable

    Then we use: Unsupervised Learning

    The model finds patterns automatically

What is Unsupervised Learning?
    Unsupervised Learning is a Machine Learning technique where models learn patterns from unlabeled data   

    Input Data -> Find Hidden Pattern

Classification	            Clustering
Has labels	                No labels
Supervised Learning	        Unsupervised Learning
Predict categories	        Find hidden groups
Example: Spam detection	    Example: Customer groups

Classification:
    Dog → Animal
    Cat → Animal
    Already labeled.

Clustering:
    Group customers automatically

No labels exist.

Use Cases of Clustering
    Clustering is used in:
        Customer segmentation
        Fraud detection
        Product recommendations
        Market analysis
        Medical diagnosis

Distance-Based Clustering
    Clustering groups similar points together

    How do we know similarity ?
    Distance

    Euclidean Distance Formula
        Distance = √[(x2-x1)² + (y2-y1)²]

        Small distance:
            More similar

        Large distance:
            Less similar

    What is K-Means?
        K-Means means:
            K = Number of clusters

        K = 3
        Cluster 1
        Cluster 2
        Cluster 3

    How K-Means Works
        Step 1:
            Choose K clusters

        Step 2:
            Create centroids

        Step 3: 
            Assign nearest points

        Step 4:
            Move centroids

        Step 5:
            Repeat until stable

Hands-On Practical - Load Dataset

    kmeans_demo.py

    import pandas as pd

    data = {
        "Age":[20,22,25,30,35,40,45,50],
        "Income":[20000,25000,30000,50000,
                65000,70000,85000,90000]
    }

    df = pd.DataFrame(data)

    print(df)

    kmeans = KMeans(
        n_clusters=3,
        random_state=42
    )

    # Train
    df["Cluster"] = kmeans.fit_predict(df)

    print(df)

    Age   Income   Cluster
    20    20000    1
    22    25000    1
    45    85000    2

    Similar customers grouped together


    import matplotlib.pyplot as plt

    plt.scatter(
        df["Age"],
        df["Income"],
        c=df["Cluster"]
    )

    plt.xlabel("Age")
    plt.ylabel("Income")

    plt.title("Customer Clusters")
    plt.show()

    Each color represents:
        Different customer group

Session Summary:
    Today we learned:
        Unsupervised Learning
        Clustering vs Classification
        Distance-based clustering
        K-Means basics
        Customer Segmentation

    This is important because many real-world datasets do not have labels.







