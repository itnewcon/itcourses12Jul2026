Handling Imbalanced Data

Learning Objectives
    Understand class imbalance problem
    Identify imbalanced datasets
    Learn why accuracy can be misleading
    Understand SMOTE technique
    Learn Class Weights
    Apply balancing techniques in Python
    Compare model performance before and after balancing


Imagine we have a fraud detection dataset:
    Total Transactions = 1000
    Normal Transactions = 990
    Fraud Transactions = 10    

Now suppose model predicts:
    Everything = Normal
    Accuracy becomes:
        990 / 1000 = 99%

    99% accuracy sounds amazing.
    Model detected ZERO fraud cases.

    Class Imbalance Problem

Today we learn how to solve this problem

What is Class Imbalance?
    When one class has significantly more records than another class.
    Class	Records
    Normal	990
    Fraud	10   


    Bias toward majority class
    Poor minority prediction
    Misleading accuracy

    Why Accuracy Becomes Dangerous?

    Suppose:
    Fraud Cases = 20
    Predicted Fraud = 0
    Accuracy may still be high.

    Therefore for imbalanced data use:
        Precision
        Recall
        F1 Score
        ROC-AUC

    What is SMOTE?
        SMOTE means:
            Synthetic Minority Over-sampling Technique        

        SMOTE creates artificial minority samples
            Before:
                Fraud = 10
                Normal = 100

                After SMOTE:

                Fraud = 100
                Normal = 100

        Why Use SMOTE?
            Benefits
                Better balance
                Better minority detection
                Improves recall

            Limitations:
                May create noisy samples
                Can increase training time

        What are Class Weights?
            Instead of creating new data, increase importance of minority class.
            Fraud mistakes = High penalty
            This tells model:
                Pay more attention to minority class              

Techniques for Imbalanced Data
    Method	        Purpose
    SMOTE	        Create synthetic samples
    Class Weights	Penalize minority mistakes
    Undersampling	Reduce majority records
    Oversampling	Duplicate minority records


Hands-On Practical 1 – Create Imbalanced Dataset
    Now we create an imbalanced dataset and see the problem

    Create File
        imbalanced_data.py   
            from sklearn.datasets import make_classification  ?? generate fake classification dataset for practicing
            from collections import Counter  // occurrences of items

            # Create dataset
            X, y = make_classification(     # generates synthetic dataset            
                n_samples=1000,             # X stores intput features (indexpendet var)
                n_features=5,           # y stores target
                n_classes=2,            # 1000 records, featres? 5 columns  classes ? 2 categories
                weights=[0.95, 0.05],   # 95% data belongs to 1 class, 5% data belongs to class 2
                random_state=42
            )

            print("Class Distribution:")

            print(Counter(y))    // count occurrences of each class label

            # Counter({0:950, 1:50})




Hands-On Practical 2
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier

    from sklearn.metrics import classification_report

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier()

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(
        classification_report(
            y_test,
            predictions
        )
    )


    model = RandomForestClassifier()

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(
        classification_report(
            y_test,
            predictions
        )
    )

    Look carefully at:
        Recall for minority class
        Usually very poor.



Hands-On Practical 3 – Apply SMOTE

Terminal: pip install imbalanced-learn

from imblearn.over_sampling import SMOTE
from collections import Counter

smote = SMOTE(random_state=42)

X_smote, y_smote = smote.fit_resample(
    X_train,
    y_train
)

print(Counter(y_smote))

# Counter({0:760, 1:760})


Hands-On Practical 4 – Train AFTER SMOTE
model = RandomForestClassifier()

model.fit(
    X_smote,
    y_smote
)

predictions = model.predict(X_test)

print(
    classification_report(
        y_test,
        predictions
    )
)


Did Recall Improve?
Did F1 Improve?





Hands-On Practical 5 – Using Class Weights

weighted_model = RandomForestClassifier(
    class_weight="balanced"
)


weighted_model.fit(
    X_train,
    y_train
)

predictions = weighted_model.predict(
    X_test
)

print(
    classification_report(
        y_test,
        predictions
    )
)


Class weights tell model:

    Minority class is more important

    No synthetic data required.


Why is 99% accuracy dangerous?
    Answer:
    Minority class may be ignored

Why use Recall in fraud detection?
    Answer:
    Missing fraud cases is costly

When should SMOTE be applied?
    Answer:
    Only on training data

    Never apply SMOTE before train-test split

Imbalanced learning is heavily used in:
    Fraud Detection
    Disease Prediction
    Intrusion Detection
    Credit Risk Models