ML on Big Data

Today we will combine everything we learned and 
build a complete Machine Learning project on big data using Apache Spark and Apache Spark MLlib

Learning Objectives
     Build an end-to-end ML pipeline
     Work on real dataset
     Train and evaluate model
     Understand full workflow used in industry

Part 1 - End-to-End ML Workflow

ML Pipeline Steps
    Data Ingestion
    Data Preprocessing
    Feature Engineering
    Model Training
    Evaluation
    Optimization

    This is the real-world industry workflow.

Part 2 - Project Problem Statement
    Predict whether a customer will buy a product 1 or not 0

    Dataset:
        age,salary,bought
        22,25000,0
        25,30000,0
        35,60000,1
        40,80000,1
        28,35000,0
        45,90000,1

Part 3 - Data Ingestion
    Loading data into Spark

    from pyspark.sql import SparkSession
    spark = SparkSession.builder \
            .appName("Final Project") \
            .getOrCreate()

    df = spark.read.csv(
        "customer_data.csv",
        header=True,
        inferSchema=True
    )

    df.show()

Part 4 - Data Preprocessing
    Clean Data
    Handle missing values

    df = df.dropna()

Part 5 - Feature Engineering
    Convert columns into feature vector
    from pyspark.ml.feature import VectorAssembler
    assembler = VectorAssembler(
        inputCols=["age","salary"],
        outputCol = "features"
    )

    data = assembler.transform(df)
    data = data.select("features","bought")


Part 6 - Model Training
    Use Logistic Regression
    from pyspark.ml.classification import LogisticRegression

    train_data, test_data = data.randomSplit([0.8, 0.2])
    lr = LogisticRegression(
        featuresCol = "features",
        labelCol="bought"
    )

    model=lr.fit(train_data)

Part 7 - Predictions
    predictions = model.transform(test_data)
    predictions.select(
        "features",
        "bought",
        "prediction"
    ).show()

Part 8 - Model Evaluation
    from pyspark.ml.evaluation import BinaryClassificationEvaluator

    evaluator = BinaryClassificationEvaluator(
        labelCol="bought"
    )

    accuracy = evaluator.evaluate(predictions)
    print("Model Accuracy:",accuracy)

Part 9 - Performance Optimization   
    Ways to improve model:
        More data
        Feature scaling
        Parameter tuning
        Try different models

        lr = LogisticRegression(maxIter=20)

Project discussion:

    What problem are we solving
        we are predicting whether a customer will buy a product or not

    What type of ML problem is this ?
        Classification Problem (Binary Classification)

    Why Classification
        Because output is 0 or 1
    
Part 2 - Data Understanding
    What are the features (inputs) ?
        Age
        Salary

    What is the label (output) ?
        Bought (0/1)

    what is the dataset format ?
        Structured data

Part 3 - Data Preprocessing
    Why do we clean data ?
        To remove:
            Missing values
            Errors
            Inconsistent data

    What method did we use for missing values ?
        dropna()

Part 4 - Feature Engineering    
    Why do we use VectorAssembler
        To combine multiple columns into a single feature vector

    What is the output column ?
        features

Part 5 - Model Training
    Which algorithml did we use ?
        Logistic regression

    Why Logistic Regression ?
        Because it is suitable for binary classification problems

    What is train-test split ?
        Train Data -> train model
        Test Data -> evaluate model
    
Part 6 - Predictions
    What does "prediction" column show ?
        Model's predicted output 0 or 1

    What does "features" column contain?
        Input values (age, salary)
    
Part 7 - Model Evaluation
    What is accuracy ?
        Percentage of correct predictions

    Why evaluate model ?
        To check how well model performs


Part 8 - Improvement & Optimization
    How can we improve model ?
        Add more data
        Feature Scaling
        Tune Parameters
        Try other algorithms

    What happens if model overfits?
        Model performs well on training data but poorly on new data
    
Part 9 - Real-World Connection
    Where can this project be used ?
        E-commerce (predict buyers)
        Marketing campaigns
        Customer trageting

    