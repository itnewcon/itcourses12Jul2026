K-Nearest Neighbors (KNN)

Learning Objectives
    Understand K-Nearest Neighbors (KNN)
    Learn distance metrics
    Understand how to choose K value
    Learn about Curse of Dimensionality
    Train KNN classifier using Python
    Compare different K values
    Plot Accuracy vs K graph

Till now we learned:
    Logistic Regression
    Classification metrics
    Confusion Matrix

    Today we learn another important classificaiton algorithm.

K-Nearest Neighbors (KNN)
    KNN is one of the simplest Machine Learning algorithms.            

    Look at nearby data points and decide based on neighbors

    Real-world examples:
        • Movie recommendation
        • Image recognition
        • Medical diagnosis

    use similar neighbor-based systems in recommendation engines

What is KNN?
    KNN means:
        K = Number of neighbors
        Nearest = Closest data points
        Neighbors = Similar data


    New student studies 5 hours
    Nearby students:
        Study Hours	Result
        4	        Pass
        5	        Pass
        6	        Pass


Distance Metrics
    KNN finds nearest points using distance.
        Euclidean Distance
            Most common distance formula.
                Distance = √[(x2-x1)² + (y2-y1)²]        


    Choosing K
        Choosing correct K is very important
        K = 1 
        K = 20

        Rule of Thumb
            k = √(number of samples)

Curse of Dimensionality
    When number of features increases:
        Distance calculations become difficult
        Data points become sparse
        KNN performance decreases


Hands-On Practical
    Now we will build a KNN classifier

    import pandas as pd
    import matplotlib.pyplot as plt

    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.metrics import accuracy_score

    iris = load_iris()

    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    knn = KNeighborsClassifier(n_neighbors=3)

    knn.fit(X_train, y_train)

    predictions = knn.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("Accuracy:", accuracy)

    
    
    Small K may fluctuate
    Large K may reduce accuracy
    Choose K with highest stable accuracy

    Which K gives best accuracy?


    KNN is used in:
        • Recommendation systems
        • Image classification
        • Pattern recognition


