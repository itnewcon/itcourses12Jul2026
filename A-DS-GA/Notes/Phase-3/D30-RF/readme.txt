Random Forest

Learning Objectives
    Understand Ensemble Learning
    Learn what is Bagging
    Understand why Random Forest performs better
    Train Random Forest model
    Compare Random Forest with Decision Tree
    Understand Feature Importance
    Build prediction models using Random Forest

Yesterday we learned: Decision Trees
    Decision Trees are easy to understand, but they have one major problem: Overfitting

    A single tree can become unstable

    So today we learn: Random Forest

    Random Forest combines multiple trees to make better decisions

    Think of it like this:
       One teacher may make mistakes
       But if 100 teachers vote together, decision becomes more accurate

    That is exactly how Random Forest works.

    Companies use ensemble models for prediction systems.

    What is Ensemble Learning?
        Ensemble means combining multiple models

        Goal:
            Improve accuracy
            Reduce overfitting
            Increase stability

    What is Random Forest?            
        Random Forest is a collection of many Decision Trees
        multiple trees vote together
        final prediction is based on majority voting


    Tree 1 => Pass
    Tree 2 => Pass
    Tree 3 => Fail

    Final Prediction => Pass

What is Bagging?
    Bagging means: Bootstrap Aggregation
    Random subsets of data are created
    Separate trees trained on each subset
    Results combined together

Why Random Forest Works Better
    Decision Tree Problems
        Overfitting
        Sensitive to data changes

    Random Forest Advantages
        More accurate
        More stable
        Reduces overfitting
        Better generalization

Feature Importance           
    Random Forest can tell: Which features are most important
    In loan approval: Salary may be more important than age



Now we will train Random Forest and compare it with Decision Tree.


from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

dt_model = DecisionTreeClassifier(max_depth=3)
dt_model.fit(X_train, y_train)
dt_predictions = dt_model.predict(X_test)
dt_accuracy = accuracy_score(y_test, dt_predictions)
print("Decision Tree Accuracy:", dt_accuracy)

rf_model = RandomForestClassifier(
    n_estimators=100,  # how many decision trees should be created inside forest
    random_state=42
)

rf_model.fit(X_train, y_train)
rf_predictions = rf_model.predict(X_test)
rf_accuracy = accuracy_score(y_test, rf_predictions)
print("Random Forest Accuracy:", rf_accuracy)


Random Forest = Multiple Decision Trees
Uses Bagging
Reduces overfitting
Improves accuracy

Random Forest is used in:
    • Loan approval systems
    • Fraud detection
    • Medical diagnosis
    • Recommendation systems