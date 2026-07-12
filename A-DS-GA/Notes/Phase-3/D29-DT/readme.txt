Decision Trees

Learning Objectives
    Understand Decision Trees
    Learn Entropy
    Understand Information Gain
    Learn Gini Index
    Understand Tree Depth & Overfitting
    Train and visualize Decision Tree model
    Compare shallow vs deep trees

Till now we learned:
    Logistic Regression
    KNN Classification

Decision Trees work like human thinking.
    Is age > 18?
        Yes → Eligible to vote
        No → Not eligible

    This step-by-step decision making forms a tree structure

    many companies use tree-based models for prediction and recommendation systems.


What is Decision Tree ?
    Decision Tree is a supervised learning algorithm used for
        Classification
        Regression

    It creates:
        Questions
        Branches
        Final Decisions

    Root Node → Main question
    Branches → Outcomes
    Leaf Node → Final prediction            


Entropy
    Entropy measures impurity or randomness.

    Simple Understanding
        Pure data → Low entropy
        Mixed data → High entropy            

Information Gain
    Which feature gives best split
    Decision tree chooses feature with: highest information gain

Gini Index:
    Another method to measure impurity
    Lower Gini = Better split

Tree Depth and Overfitting
    Small Depth
        Simple tree
        May underfit

    Large Depth
        Very complex tree
        May overfit


Hands-On Practical
    Now we will train and visualize a Decision Tree model.  

    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.metrics import accuracy_score
    from sklearn import tree

    import matplotlib.pyplot as plt

    iris = load_iris()

    X = iris.data
    y = iris.target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = DecisionTreeClassifier(max_depth=3)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print("Accuracy:", accuracy)

    plt.figure(figsize=(12,8))

    tree.plot_tree(
        model,
        filled=True,
        feature_names=iris.feature_names,
        class_names=iris.target_names
    )

    plt.show()




Smaller depth = simple model
Larger depth = complex model
Decision Trees split data step-by-step
Entropy & Gini help choose best split
Tree depth controls complexity

Decision Trees are used in:
    • Loan approval systems
    • Medical diagnosis
    • Fraud detection
    • Customer segmentation

Assignment


Compare Shallow vs Deep Tree

Train model with:
    max_depth = 1
    max_depth = 3
    max_depth = 5

Compare accuracy
Observe tree complexity        

Which depth performs best?
Which tree is overfitting?
Which tree is easiest to understand?

Session Summary
    Decision Trees
    Entropy
    Information Gain
    Gini Index
    Tree Depth and Overfitting
    Tree visualization
