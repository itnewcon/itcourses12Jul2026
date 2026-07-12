Support Vector Machine (SVM)

Learning Objectives
    Before we begin todays session, lets' understand what we will learn,

        Understand Support Vector Machine (SVM)
        Learn what is a Hyperplane
        Understand Margin
        Learn Kernel Trick
        Understand difference between Linear vs RBF kernel
        Train SVM model using Python
        Visualize decision boundary
        Compare SVM with Logistic Regression

Topic Introduction
    Till now we learned:
        Logistic Regression
        KNN
        Decision Trees
        Random Forest

    Today we learn a very powerful algorithm used for classification: SVM

    SVM is especially useful for:
        Complex classification problems
        High-dimensional data
        Text classification
        Image recognition
    
    Companies use SVM-like concepts in AI systems

What is SVM ?
    SVM tries to find the best boundary between classes
        Separate apples and oranges
        Separate spam and non-spam emails

Hyperplane
    Hyperplane is the decision boundary
        Class a | Hyperplane | Class B

    SVM tries to create best separating line/plane

Margin
    Margin is the distance between Hyperplane and nearest data points

Note: Larger margin = Better generalization 
      SVM tries to maximize margin

Support Vectors
    Support Vectors are nearest points to Hyperplane
    These  points are most important

Kernel Trick
    Sometimes data cannot be separated using straight line.
    Example:
        Circular data
        Curved patterns

    So SVM uses:
        Kernel Trick

    Kernel converts data into higher dimensions where separation becomes easier

Types of Kernels
    Linear Kernel
        Used when data is linearly separable
        Straight boundary
    
    RBF Kernel
        Used for non-linear data
        Creates curved boundaries

Linear vs RBF Kernel
Feature	    Linear	        RBF
Boundary	Straight line	Curved
Complexity	Simple	        Complex
Use Case	Linear data	    Non-linear data


Hands-On Practical

import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

iris = load_iris()

X = iris.data[:, :2]
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

linear_model = SVC(kernel="linear")
linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)
linear_accuracy = accuracy_score(y_test,   linear_predictions)

print("Linear Kernel Accuracy:", linear_accuracy)


rbf_model = SVC(kernel="rbf")
rbf_model.fit(X_train, y_train)

rbf_predictions = linear_model.predict(X_test)
rbf_accuracy = accuracy_score(y_test,   rbf_predictions)

print("Linear Kernel Accuracy:", rbf_accuracy)


SVM is used in:
    • Face recognition
    • Spam detection
    • Text classification
    • Bioinformatics
Companies use advanced classification models in AI systems.

Summary:
    we learned:
        Support Vector Machine
        Hyperplane
        Margin
        Kernel Trick
        Linear vs RBF Kernel

    SVM is one of the most powerful algorithms for classification tasks.
