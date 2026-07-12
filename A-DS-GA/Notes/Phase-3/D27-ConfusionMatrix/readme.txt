Confusion Matrix, Precision, Recall & F1 Score

Learning Objectives
    Understand why Accuracy alone is not enough
    Learn Confusion Matrix
    Understand: Precision, Recall, F1 Score
    Evaluate classification models properly
    Use evaluation metrics in Python
    Interpret model performance

    Yesterday we learned: 
        Logistic Regression
        Classification problems
        Accuracy score

    Accuracy alone can sometimes be misleading.

    Suppose:
        • 95 students passed
        • 5 students failed

        If model predicts EVERYONE as pass: Accuracy still becomes 95%

        That is why we need:
            Confusion Matrix
            Precision
            Recall
            F1 Score

        These metrics are used in real-world AI systems for fraud detection, medical AI,
        Spam Filtering, and recommendation systems.

        Confusion Matrix shows:: Correct predictions, Wrong predictions
        Structure of Confusion Matrix
            Actual / Predicted	Positive	Negative
            Positive	        TP	        FN
            Negative	        FP	        TN


        TP – True Positive
        Model correctly predicts positive

        TN – True Negative
        Model correctly predicts negative

        FP – False Positive
        Model predicts positive wrongly     

        FN – False Negative   
        Model predicts negative wrongly

    Precision
        Formula:
            Precision = TP / (TP + FP)   

        Out of all predicted positives,
        how many were actually correct?

    Recall
        Formula:
        Recall = TP / (TP + FN)        

    F1 Score
        Formula:

        F1 = 2 × (Precision × Recall) / (Precision + Recall)        

    F1 Score balances Precision and Recall

    When to Use What?
        Metric	        Important When
        Accuracy	    Balanced data
        Precision	    False positives costly
        Recall	        False negatives costly
        F1 Score	    Need balance

    Fraud Detection
        False Positive = valid transaction blocked
        Precision important
    
    Medical Diagnosis
        False Negative dangerous
        Recall important


Hands-On Practical
    Now we will calculate Confusion Matrix and evaluation metrics.

    import pandas as pd
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split
    
    from sklearn.metrics import (
        confusion_matrix,
        precision_score,
        recall_score,
        f1_score,
        accuracy_score
    )

    # Step 2: Create dataset
    data = {
        "StudyHours": [1,2,3,4,5,6,7,8,9,10],
        "Pass": [0,0,0,0,1,1,1,1,1,1]
    }

    df = pd.DataFrame(data)

    X = df[["StudyHours"]]
    y = df["Pass"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    model = LogisticRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    cm = confusion_matrix(y_test, predictions)
    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)

    print("Confusion Matrix:\n", cm)

    print("\nAccuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)



    [[1 0]
    [0 2]]    

    1 correct negative
    2 correct positive
    No wrong predictions

    TP = Correct Pass
    TN = Correct Fail
    FP = Wrong Pass
    FN = Wrong Fail

    These metrics are used in:
        • Medical AI
        • Fraud detection
        • Face recognition
        • Spam filtering    

    Assignment:
        Evaluate Classification Model
            1. Create your own dataset
            2. Train Logistic Regression model   
            3. Calculate: CM, Precision, Recall, F1 Score

    What we learned:
        Confusion Matrix
        Precision
        Recall
        F1 Score
        Why accuracy alone is not enough
        Evaluated classificaiton model properly

        These metrics are extremely important in real-world AI systems.          