Introduction to Machine Learning with Spark MLlib

    Until now we learned Big Data Concepts, Data PreProcessing and FE.
    Today we will start ML on Big Data using Spark.

    ML + Big Data = Scalable Intelligent systems

    ML = algorithm that learn patterns from data and make predictions.

Examples:
    Email spam detection
    Product recommendations
    Fraud detection
    Customer churn prediction

Part 1 - What is MLlib ?
    Apache Spark MLlib is the machine learning library of Apache Spark.
    It provides scalable MLA that work on large datasets distributed across clusters

    Normal ML libraries work on single machines.
    MLlib works on distributed big data systems


    Features of MLlib ?
        1. Classification algorithms
            Logistic Regression
            Decision Trees
            Random Forest

            Used for predicting categories

            Example:
                Spam vs Not Spam

        2. Regression algorithm
            Used for predicting numeric values
            Example:
                House Price Prediction

        3. Clustering algorithms
            Group similar data points
            Customer segmentation

        4. Recommendation systems
            Example:
                Movie recommendations
        
        5. Feature engineering tools
            Scaling
            Encoding
            PCA
        
        MLlib integrates easily with Spark DataFrames and pipelines.



Part 2 – MLlib Architecture
    MLlib has two main layers.

    MLlib Core Algorithms
        These include:
            Classification
            Regression
            Clustering
            Recommendation

            They run on Spark’s distributed computing engine.

    ML Pipeline API

        Provides tools for:
            Feature engineering
            Model training
            Model evaluation

            Data → Feature Engineering → ML Algorithm → Prediction

    Dataset
    ↓
    Preprocessing
    ↓
    Feature Engineering
    ↓
    Model Training
    ↓
    Prediction            


Part 3 – ML Pipeline Concept
    A ml pipeline is a sequence of steps used to build an ML model

    Example: 
    1. Load dataaset
    2. Clean data
    3. Encode categorical variables
    4. Assemble features
    5. Train ML model

    Spark pipelines make ML workflows:
        reusable
        scalable
        easy to manage

    pipeline components:
        StringIndexer
        OneHotEncoder
        VectorAssembler
        ML Algorithm

    Each step is called a stage.

    Pipeline = sequence of stages.


Part 4 – Supervised vs Unsupervised Learning
    Machine learning algorithms are broadly divided into two types.

    Supervised Learning
        Uses labeled data.

        Dataset contains:
            Input features + correct output.

        Example dataset:

        Age	Salary	Purchased
        25	50000	Yes
        30	60000	No

        Goal:
            Predict the target variable.

            Examples:
                Logistic Regression
                Decision Trees
                Linear Regression


        Unsupervised Learning
            No labeled output.

            Goal:
            Find patterns or groups.
            Example dataset:

                Customer Age	Spending

            Algorithm finds groups automatically.

            Example:
            Customer segmentation.

            Algorithms:
                K-Means
                Hierarchical clustering                


    What is the difference between supervised and unsupervised learning?


Part 5 - Model Training Workflow in Spark
    Training a machine learning model follows a standard workflow


    Step 1 – Load dataset
        Data may come from:
            CSV
            Database
            Parquet files

    Step 2 – Preprocess data
        Tasks include:
            Handling missing values
            Encoding categorical variables
            Feature scaling

    Step 3 – Feature engineering
        Example:
            Combine features using VectorAssembler.

    Step 4 – Train model
        Apply ML algorithm.

        Example:

        Logistic Regression. 

    Step 5 – Evaluate model
        Measure model performance. 

    These steps form the machine learning workflow.                      


Part 6 – Train-Test Split
    If we train a model on all data, how do we know it works well on new data?

    We split dataset into two parts.

    Training Data
        Used to train the model.
        Usually 70–80% of dataset.

    Testing Data
        Used to evaluate model performance.
        Usually 20–30%.

    Example:
        Dataset = 1000 records
        Training set = 800
        Test set = 200

    Spark provides:

        train_df, test_df = df.randomSplit([0.8,0.2])

        Now we train model on train_df and evaluate using test_df.


Part 7 – Model Evaluation Basics
    After training a model, we must measure its performance.

    Common metrics for classification:

        Accuracy
            Percentage of correct predictions.

            Formula:
                Accuracy = Correct Predictions / Total Predictions

        Precision
            Measures correctness of positive predictions.

    Recall
        Measures how many actual positives were detected.

    F1 Score
        Balance between precision and recall.

    Different problems require different metrics.

Part 8 – Hands-on: Simple ML Model Training in Spark

    students.csv

age,marks,passed
20,80,1
21,70,0
22,90,1
23,60,0
24,85,1


Step 1 – Create Spark session
    from pyspark.sql import SparkSession

    spark = SparkSession.builder.appName("MLExample").getOrCreate()

Step 2 – Load dataset
    df = spark.read.csv("students.csv", header=True, inferSchema=True)
    df.show()

Step 3 – Create feature vector
    from pyspark.ml.feature import VectorAssembler

    assembler = VectorAssembler(
        inputCols=["age","marks"],
        outputCol="features"
    )

    df = assembler.transform(df)    

Step 4 – Train-Test Split
    train_df, test_df = df.randomSplit([0.8,0.2])

Step 5 – Train model
    from pyspark.ml.classification import LogisticRegression

    lr = LogisticRegression(
        featuresCol="features",
        labelCol="passed"
    )

    model = lr.fit(train_df)

Step 6 – Make predictions
    predictions = model.transform(test_df)
    predictions.show()

    The model predicts whether a student passes based on age and marks.

    