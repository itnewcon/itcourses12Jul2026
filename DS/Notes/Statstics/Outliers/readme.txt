What is XGBoost?
    Extreme Gradient Boosting

    speed
    regularization
    handling missing values
    parallel processing

    gives best accuracy.

Why XGBoost is powerful
    regularization ?
        controls overfitting using:
            L1 regularization
            L2 regularization
        
    Tree Pruning
        instead of growing full trees then pruning later, XGBoost stops splitting when improvement is small.

    Parallel Processing
        XGBoost can train trees in parallel, making it very fast

    Handles Missing Values Automatically
        if a dataset has:
            NaaN values

        XGBoost Automatically learns the best direction for missing values in the tree.
        No need for manual imputation

    Built-in Overfitting Control
        Parameters like:
            max_depth
            learning_rate
            subsample
            lambda
            alpha

    
Important XGBoost Parameters
Parameter	    Meaning
n_estimators	number of trees
learning_rate	step size
max_depth	    tree depth
subsample	    sample fraction
colsample_bytree	feature fraction
reg_lambda	L2 regularization
alpha	L1 regularization
        

Installing XGBoost
    Install using pip:
        pip install xgboost

    from xgboost import XGBClassifier

Practical Implementation
    We will use the Breast Cancer Wisconsin dataset

    from sklearn.datasets import load_breast_cancer
    from sklearn.model_selection import train_test_split

    data = load_breast_cancer()

    X = data.data
    y = data.target

    X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.2)

    from sklearn.ensemble import RandomForestClassifier
    rf = RandomForestClassifier(n_estimators=100)

    rf.fit(X_train,y_train)
    rf_pred = rf.predict(X_test)

    # Train Gradient Boosting
    from sklearn.ensemble import GradientBoostingClassifier
    gb = GradientBoostingClassifier()
    gb.fit(X_train, y_train)
    gb_pred = gb.predict(X_test)

    # Train XGBoost

    from xgboost import XGBClassifier
    xgb = XGBClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=3
    )

    xgb.fit(X_train,y_train)
    xgb_pred = xgb.predict(X_test)

Evaluate Models
    Accuracy ?

    from sklearn.metrics import accuracy_score
    print("RF Accuracy:",accuracy_score(y_test,rf_pred))
    print("GB Accuracy:",accuracy_score(y_test,gb_pred))
    print("XGB Accuracy:",accuracy_score(y_test,xgb_pred))


    Random Forest ?
    Gradient Boosting ?
    XGBoost  ?



Simple definition or Understanding for all 3:
    Random Forest:

        Many trees
        Independent voting

    Boosting:
        Trees learn from previous mistakes

    XGBoost:
        Boosting + optimization + regularization    


Without regularization:
    Memorizes every question

    Result:
    Fails new questions

With regularization:
    Learns concepts instead of memorizing

Result:
    Solves new problems

Regularization is used in:
Linear Regression
Logistic Regression
Neural Networks
Gradient Boosting
XGBoost    