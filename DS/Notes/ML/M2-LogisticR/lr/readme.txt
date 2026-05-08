Logistic Regression

What is LR ?
    Logistic Regression is used when the output is YES or NO

    Linear Regression -> Predicts Numbers  [ 0 and 100 ]

    LR is used for 
        Email -> SPAM or Not SPAM
        Student -> Pass or Fail
        Customer -> Buy or Not Buy
        Patient -> Disease Yes or No

        So the output is binary

        0 -> No
        1 -> Yes

Predict whether a student will PASS or FAIL

Learning Objectives
    Understand when to use LR
    Know the difference between Linear R and Logistic R
    Build a classification model
    Predict YES/ NO type of outputs
    probability based prediction

Step 1 - Dataset Understanding
    csv - comma separated value
    StudyHours  Result
    1           0
    2           0
    3           0
    4           1
    5           1
    6           1

    Input - StudyHours
    Output - Result 1/0  1 Pass  0 - Fail

Step 2 - Why NOT Linear Regression ?

    Can output be like -1  or  1.5

    So we need a model that gives output 0 and 1
    represents probability.

Use Logistic R
    Output variable is categorical
    Binary classification 
    You want probability prediction
    used for classification

Use Linear R when ?
    Output variable is continuous
    predicting numeric values
    house price prediction
    salary prediction
    temperature prediction
    sales forecasting
    Output any number
    Used for regression


Step 3 - Logistic Function
    Output is always between 0 and 1
        >= 0.5  [ 1 Pass ]
        < 0.5   [ Fail 0 ]

Step 4 - ML Workflow
    CSV - DataFrame - X & y - Model - Prediction

    Same as Linear Regression
    Only the algorithm changes















    