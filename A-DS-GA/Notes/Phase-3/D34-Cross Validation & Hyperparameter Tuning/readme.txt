Cross Validation & Hyperparameter Tuning

Learning Objectives
    Understand why train-test split is not always sufficient
    Learn K-Fold Cross Validation
    Understand Hyperparameter Tuning
    Learn GridSearchCV
    Learn RandomizedSearchCV
    Tune Random Forest model
    Tune SVM model
    Improve model performance systematically

Till now we have learned many Machine Learning algorithms:
    Logistic Regression
    KNN
    Decision Trees
    Random Forest
    Naive Bayes

    But one important question remains:
        how do we know we are using BEST settings for our model ?

    Random Forest has:
        Number of trees
        Maximum depth
        Minimum samples split        

    SVM has:
        Kernel
        C value
        Gamma value

    If we choose poor values, model performance may suffer.
    Today we will learn how Data Scientists automatically find the best settings.

    This process is called: Hyperparameter Tuning

What is Cross Validation?
    Normally we do :
        Training Data = 80%
        Testing Data = 20 %

    But what if test data is usually easy or difficult
    Results may become misleading
    To solve this problem we use: Cross Validation


K-Fold Cross Validation
    Dataset = 100 Recordss
    K = 5

    The data is divided into:
    Fold 1 - 20%
    Fold 2 - 20 %
    Fold 3 - 20 %
    Fold 4 - 20 %
    Fold 5 - 20 %

    Round 1:
        Train = Fold 2,3,4,5
        Test = Fold 1

    Round 2:
        Train = Fold 1,3,4,5
        Test = Fold 2

    and so on...

    Average Accuracy

    Benefits:
       Better evaluation
       Uses entire dataset
       More reliable results

What is Hyperparameter Tuning?
    Hyperparameters are settings we choose before training.

    Random Forest:
        n_estimators = 100
        max_depth = 5

    KNN:
        n_neighbors = 3

    SVM:
        kernel = "rbf"

    Goal: Find best values automatically

GridSearchCV
    Grid Search tries every possible combination. 

    n_estimators = [50,100]
    max_depth = [3,5]   

    Combinations:
        50,3
        50,5
        100,3
        100,5

    All combinations are tested.
    Best one is selected.

RandomizedSearchCV
   Instead of checking all combinations: 
        Randomly selects some combinations
        Benefits
            Faster
            Useful for large datasets



Hands-On Practical 1 – K-Fold Cross Validation
    Step 1: Open VS Code
        Create file: cross_validation_demo.py
            from sklearn.datasets import load_iris
            from sklearn.ensemble import RandomForestClassifier
            from sklearn.model_selection import cross_val_score

            iris = load_iris()

            X = iris.data
            y = iris.target

            model = RandomForestClassifier()
            scores = cross_val_score(
                model,
                X,
                y,
                cv=5
            )

            print("Fold Scores:")
            print(scores)

            print("\nAverage Accuracy:")
            print(scores.mean())


        Example:
            [0.96 0.93 1.00 0.96 1.00]

            Average Accuracy:
            0.97

        Meaning:
            Each fold has its own accuracy.
            Final score is average.

Hands-On Practical 2 – Tune Random Forest Using GridSearchCV
    from sklearn.datasets import load_iris
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import GridSearchCV

    iris = load_iris()

    X = iris.data
    y = iris.target

    params = {
        "n_estimators": [10, 50, 100],
        "max_depth": [2, 3, 5]
    }

    rf = RandomForestClassifier()

    grid = GridSearchCV(
        rf,
        params,
        cv=5
    )

    grid.fit(X, y)

    print("Best Parameters:")
    print(grid.best_params_)

    print("\nBest Score:")
    print(grid.best_score_)


Grid Search tries:

    10 trees + depth 2
    10 trees + depth 3
    10 trees + depth 5

    50 trees + depth 2
    50 trees + depth 3
    50 trees + depth 5

    100 trees + depth 2
    100 trees + depth 3
    100 trees + depth 5


    Then chooses the best.


Hands-On Practical 3 – Tune SVM
    from sklearn.datasets import load_iris
    from sklearn.model_selection import GridSearchCV
    from sklearn.svm import SVC

    iris = load_iris()

    X = iris.data
    y = iris.target

    params = {
        "kernel": ["linear", "rbf"],
        "C": [0.1, 1, 10]
    }

    svm = SVC()

    grid = GridSearchCV(
        svm,
        params,
        cv=5
    )

    grid.fit(X, y)

    print("Best Parameters:")
    print(grid.best_params_)

    print("\nBest Accuracy:")
    print(grid.best_score_)

Hands-On Practical 4 – RandomizedSearchCV
    from sklearn.datasets import load_iris
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import RandomizedSearchCV

    iris = load_iris()

    X = iris.data
    y = iris.target

    params = {
        "n_estimators": [10,50,100,150,200],
        "max_depth": [2,3,4,5,6,7]
    }


    rf = RandomForestClassifier()

    random_search = RandomizedSearchCV(
        rf,
        params,
        n_iter=5,
        cv=5,
        random_state=42
    )

    random_search.fit(X, y)

    print("Best Parameters:")
    print(random_search.best_params_)

    print("\nBest Score:")
    print(random_search.best_score_)

Industry Usage
    Hyperparameter tuning is used in:
        Credit Risk Prediction
        Medical Diagnosis
        Fraud Detection
        Recommendation Systems

    






