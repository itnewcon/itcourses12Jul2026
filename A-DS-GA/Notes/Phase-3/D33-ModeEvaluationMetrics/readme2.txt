
Why Evaluation is Important?
    A model may:
        Have high accuracy        
        Still make dangerous mistakes

    Example:
        Medical diagnosis
            Predicting sick patient as healthy is dangerous 

        So we need multiple evaluation metrics

    Accuracy
        Accuracy = Correct Predictions / Total Predictions

        Out of all predictions, how many were correct ?

    Precision

        Formula:
            Precision = TP / (TP + FP)

            Out of predicted positives, how many were actually correct

    Recall
        Formula:
            Recall = TP / (TP + FN)

        Out of actual positives, how many model identify ?
        
    F1 Score

        Formula:

        F1 = 2 × (Precision × Recall) / (Precision + Recall)

        Balances Precision and Recall    


    Confusion Matrix
        Structure:

        Actual / Predicted	Positive	Negative
        Positive	        TP	        FN
        Negative	        FP	        TN

        10 Questions

        TP - 6
        FP - 4

        10 - True

        Precision
            Formula: Precision = 6 / (6 + 4) = 0.6


    ROC Curve:
        ROC Curve shows:
            Model performance at different thresholds

    AUC ? AUC means Area Under Curve

    AUC closer to 1 = Better model
    AUC closer to 0.5 = Poor model

Hands-On Practical
   Now we will evaluate classification models and plot ROC curve.

   import matplotlib.pyplot as plt

    from sklearn.datasets import load_breast_cancer
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression

    from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        f1_score,
        confusion_matrix,
        roc_curve,
        roc_auc_score
    )     

    data = load_breast_cancer()

    X = data.data
    y = data.target

    X_train, X_test, y_train, y_test = train_test_split(  X, y, test_size=0.2, random_state=42 )


    model = LogisticRegression(max_iter=5000)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)
    cm = confusion_matrix(y_test, predictions) 

    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)
    print("\nConfusion Matrix:\n")
    print(cm)


ROC Curve is used to evaluate a classification model.
Mostly used in:
    Logistic Regression
    Random Forest

Plot ROC Curve
    
    # Step 8: Predict probabilities
    probabilities = model.predict_proba(X_test)[:, 1]   # [:, 1] ? all rows, second column

    # Step 9: ROC values
    fpr, tpr, thresholds = roc_curve(
        y_test,
        probabilities
    )

    auc = roc_auc_score(y_test, probabilities)  # higher AUC better classifier

    # Step 10: Plot ROC curve
    plt.plot(fpr, tpr, label="AUC = " + str(auc))
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curve")
    plt.legend()
    plt.show()

    How well model separates Positive and Negative classes.


A bank predicts:
    1 = Loan Defaulter
    0 = Safe Customer

    Model gives probability:
        Customer	Probability
        A	        0.95
        B	        0.80
        C	        0.20

    ROC checks:

        At different cutoff thresholds, how good is model?

True Positive Rate (TPR)
        Also called Recall.

        Formula:

        TPR=  TP / ( TP+FN )
        
        Meaning:
            Out of actual positive cases,
            how many did model correctly identify?

False Positive Rate (FPR)
    Formula:
        FPR= FP / (FP+TN)
            
    Meaning:
        Out of actual negative cases,
        how many were wrongly predicted positive?                


ROC Curve

    ROC Curve plots:
        X-axis	                Y-axis
        False Positive Rate	    True Positive Rate

    Good model:
        High TPR
        Low FPR

    So curve should go toward top-left corner.

AUC Score

    AUC = Area Under Curve

    AUC	    Meaning
    1.0	    Perfect model
    0.9	    Excellent
    0.8	    Good
    0.5	    Random guessing    