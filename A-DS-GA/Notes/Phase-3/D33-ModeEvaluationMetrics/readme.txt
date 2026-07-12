Model Evaluation Metrics
    How Do Companies Decide which ML model is actually Good ?

    Till now, we learned many ML classification algorithms like:
        logistic regression
        KNN
        Decision Tree
        Random Forest
        SVM
        Naive Bayes

    Now come the most important business question:
        Which model should we trust in production ?

    Because building a model is easy 
    But deploying a wrong model can:
        lose money
        approve fraud
        reject good customers
        misdiagnose patients
        or create dangerous predictions

    Today's session is about:
        Model Evaluation Metrics

    This is one of the most important topics in ML interviews and projects


Learning Objectives
    Understand why model evaluation is important
    Learn:
        Accuracy
        Precision
        Recall
        F1 Score
        ROC-AUC
        Confusion Matrix

    Understand business impact of wrong predictions
    Evaluate classification models properly
    Plot ROC Curve
    Compare multiple ML models
    Create model comparison report


if a model gives 99% accuracy, is it always a good model ?
    not always

    today we will understand why ?

Business Example
    Cancer Detection
        Suppose:
            1000 patients tested
            Only 10 patients actually have cancer

        Model predicts:
            Everyone is healthy

        Accuracy becomes:
            Accuracy = 990 / 1000 = 99%

        WOW! 99% accuracy
            - model failed to detect all cancer patients
            - So accuracy alone is dangerous

    Why Evaluation Metrics Matter
        Different businesses care about different mistakes
                    dangerous mistake
        Medical ->  Sick patient predicted healthy
        Banking ->  Fraud transaction predicted safe
        Spam Filter -> Important email marked spam
        Loan Approval -> Defaulter approved
        Self-driver Car -> Pedestrian not detected

    Before metrics, Understand prediction outcomes

    Confusion Matrix
        Confustion Matrix tells:
            Where model is correct and where models is wrong ?

            Actual / Predicted      Positive           Negative
            Positive                  TP                FN
            Negative                  FP                TN


        Positive = Disease Exists

        TP  -> Sick person correctly identified
        TN  -> Healthy person correctly identified
        FP  -> Healthy person wrongly predicted Sick
        FN  -> Sick person wrongly predicted healthy

        Most Dangerous Error? 
            Which is more dangerous in healthcare ?

            FN ?
                Because patient actually sick
                model says healthy
            
        Suppose hospital tested 20 patients
        Sick = Positive
        Healthy = Negative

            Actual          Predicted     Result
            Sick            Sick           TP    
            Sick            Sick           TP
            Sick            Healthy        FN
            Healthy         Sick           FP
            Healthy         Healthy        TN


            Count TP ?  2
            Count FP ?  1
                        model predicted wrongly sick
                        patient is Healthy but predicted sick

            Count FN ?  1
                        model predicted wrongly healthy 
                        patient is sick but model predicted healthy
            Count TN ?  1


                Actual / Predicted              Positive           Negative(healthy)
                    Positive(sick)                  TP  2              FN 1(s as h)
                    Negative(healthy)               FP  1              TN 1(h as h)


    TP - Sick person correctly caught
    FP - Healthy person wrongly scared
    FN - Sick person missed by model
    TN - Healthy person correctly ignored

Real hospital interpretation
    2 sick patients correctly detected
    1 sick patient missed -> dangerous
    1 healthy patient wrongly detected as sick
    1 healthy patient correctly identified as healthy

Topic Introduction
    Till now we learned many classification algorithms:
        Logistic Regression
        KNN
        Decision Tree
        Random Forest
        SVM
        Naive Bayes

    But an important question is:
       Which model is best? Model Evaluation Metrics

    Companies care deeply about model evaluation because wrong predictions can be very costly.




Example:
    Suppose a bank checks whether transactions are Fraud or Not Fraud

    Actual      Predicted
    Fraud       Fraud
    Fraud       Not Fraud
    Not Fraud   Fraud
    Not Fraud   Not Fraud
    Fraud       Fraud
    Not Fraud   Not Fraud
    Fraud       Fraud
    Not Fraud   Fraud


    Positive = Fraud
    Negative = Not Fraud


    Actual      Predicted       Type
    Fraud       Fraud           
    Fraud       Not Fraud
    Not Fraud   Fraud
    Not Fraud   Not Fraud
    Fraud       Fraud
    Not Fraud   Not Fraud
    Fraud       Fraud
    Not Fraud   Fraud

            Count TP ?  3
            Count FP ?  2                    
            Count FN ?  1                        
            Count TN ?  2
    
    Precision is 60%  3/5 = TP / (TP + FP)
    Recall is 75% 3/4 = TP / (TP + FN) = 3 TP / (TP 3 Fraud correctly detected and FN 1 missed )
    
    Real Bank Interpretation
        TP - 3 Fraud detected as Fraud 3            
        FP - 2 genuine customers wrongly blocked
        FN - 1 fraud missed - dangerous
        TN - 2 genuine customers correctly allowed



Accuracy    
    Out of all predictions,
    how many predictions were correct

    Accuracy =  (TP + TN)  / (TP + TN + FP + FN )

    Total predictions = 100
    Correct predictions = 92

    accuracy = 92 / 100 = 92%

    When is accuracy enough ?
        balanced datasets
        equal importance for all mistakes
    


    Precision
        out of predicted positive cases,
        how many actually positive ?

        Precision = TP /  ( TP + FP )
        
            Spam Detection
                Email mode marked 100 emails as spam
                actually only 80 were spam
                80 / 100 = 80%
            
            20% important emails were wrongly sent to spam
            That is: False Positives

        When Precision Matters
            Spam Detection  -  Don't block important emails
            Loan Approval   -  Don't reject good customers
            Fraud Detection  - Don't block genuine users

        
    Recall
        Out of actual positive cases,
        how many did model successfully identify ?

        Recall = TP / (TP + FN)

        Cance Detection
            50 patients actually have cancer
            model identified only 45

            45 / 50 = 90%
            10% cancer patients missed

        
        Previous Example:
            Find, what model detected vs (what detected + what skipped FN)
            TP - 3 Fraud detected as Fraud 3            
            FP - 2 genuine customers wrongly blocked
            FN - 1 fraud missed - dangerous
            TN - 2 genuine customers correctly allowed

            3/4 = 75% 

            25% frauds missed


    When Recall Matters
        Disease Detection   -    Don't miss sick patients
        Fraud Detection - catch all fraudsters
        Security systems  - Detect threats

    Precision vs Recall
    Precision                               Recall
    Focusses on prediction quality          Focusses on capturing positives
    FP reduction                            FN Reduction
    Important when false alarms costly      Important when missing cases dangerous

    Precision: When model says YES, how often is it correct ?
    Recall: Out of all actual YES cases, how many found ?


