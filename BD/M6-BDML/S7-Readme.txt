Classification - Logistic Regression

Last session we introduced ML using Spark

Today we will learn our first classification algorithm - LR

In many real-world problems we want to predict categories

Examples:
    Email → Spam or Not Spam

    Loan → Approved or Rejected

    Disease → Positive or Negative

    Customer → Will buy or not buy

    These problems are called classification problems.

    Classification = Predicting a category (class)

Part 1 - Classification Concepts
    Classification is a supervised learning problem

    Dataset contains
        Input features + Correct Labels

        Example dataset:
            Age	Salary	Purchased
            25	50000	Yes
            30	60000	No
            35	80000	Yes

            Here:
                Age, Salary → features
                Purchased → label

            Goal:
                Predict whether a customer will purchase.

    Types of Classification
        Binary Classification

        Two possible classes.

        Examples:
            Spam / Not Spam
            Fraud / Not Fraud
            Pass / Fail

        Logistic Regression is mainly used for binary classification.                


    Multi-class Classification
        More than two classes.

        Examples:

            Image recognition

            Cat / Dog / Bird

        Explain:
        Today we focus on binary classification.

Part 2 - Logistic Regression
    Despite the name, Logistic Regression is used for classification, not regression.
    Probability = 0.8 → class = Yes
    Probability = 0.2 → class = No

    Logistic Regression predicts probability using a mathematical function called the Sigmoid function.


    Suppose model predicts:

        Probability customer buys product = 0.75
        If threshold = 0.5

        Prediction = Yes.
        Logistic Regression finds the best line that separates two classes.

Part 3 - Sigmoid Function
    The sigmoid function converts any number into a value between 0 and 1.
        σ(z) = 1 / (1 + e⁻ᶻ)        

    Input = any real number
    Output = probability

    Input	Sigmoid Output
    -5	    0.01
    0	    0.5
    5	    0.99

    If probability > 0.5 → class = 1
    If probability < 0.5 → class = 0

    Sigmoid curve looks like S-shape.
    It smoothly converts values into probabilities.

Part 4 – Cost Function & Intuition
    During training, the model must learn the best parameters
    To do this, we measure error using a cost function

    For Logistic Regression we use:
        Log Loss (Cross-entropy Loss)

    Concept:
        If prediction is close to actual value - low error
        if prediction is far from actual value -> hight error

        Actual = 1
        prediction=0.9 -> Good

        Actual = 1
        prediction = 0.1 -> bad

        Training algorithm tries to minimize the cost function.
        This process is called optimization.

    What does the sigmoid function output?



Part 5 - Implementing LR in Spark
    Now we implement logistic regression using the Spark ML library
    Apache Spark MLlib inside Apache Spark.

    Example Dataset
    students.csv
    age,marks,passed
    20,80,1
    21,70,0
    22,90,1
    23,60,0
    24,85,1

    Predict whether a student passes or fails.

    Step 1 – Start Spark Session
        from pyspark.sql import SparkSession

        spark = SparkSession.builder.appName("LogisticRegressionExample").getOrCreate() 
        
    Step 2 - Load Dataset
        df = spark.read.csv("students.csv", header=True, inferSchema=True)
        df.show()

    Step 3 – Create Feature Vector
        from pyspark.ml.feature import VectorAssembler

        assembler = VectorAssembler(
            inputCols=["age","marks"],
            outputCol="features"
        )

        df = assembler.transform(df)

    Step 4 – Train-Test Split
        train_df, test_df = df.randomSplit([0.8,0.2])
    
    Step 5 - Train LR Model
        from pyspark.ml.classification import LogisticRegression
        lr = LogisticRegression(
            featuresCol = "features",
            labelCol = "passed"
        )

        model = lr.fit(train_df)

    Step 6 - Make Predictions
            predictions = model.transform(test_df)
            predictions.show()

            The model predicts whether a student passes.        


Part 6 - Model Evaluation Metrics
    After training a model, we must measure performance

    Accuracy
        Percentage of correct predictions
        Accuracy = Correct Predictions / Total Predictions

        90 correct out of 100 -> Accuracy = 90%

    Precision
        Precision measures correctness of positive predictions.
        precision = TP / (TP + FP)

    Recall
        Recall measures how many actual positives were detected
        Recall = TP / (TP + FN)

    F1 Score
        Balance between precision and recall
        F1= 2 * (Precision * Recall) / (Precision + Recall)

        F1 score is useful when classes are imbalanced


Part 7 - Hands-on Binary Classification Project
    customer_purchase.csv
    age,salary,bought
    22,30000,0
    35,60000,1
    40,80000,1
    28,35000,0
    45,90000,1

    Predict whether customer will buy a product.

    Load Dataset
    Create feature vector
    Train Logistic Regression Model
    Predict Outcomes
    Evaluate model performance

    What type of problem does Logistic Regression solve?
        BInary classification

    What does the sigmoid function output?
        probability between 0 and 1

    Name two evaluation metrics
        Accuracy, Precision, Recall, F1 score

    
This project teaches the complete ML pipeline:
    Load dataset
    Feature engineering
    Train-test split
    Train model
    Predict results
    Evaluate model






