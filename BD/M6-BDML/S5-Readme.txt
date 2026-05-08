Feature Engineering

Yesterday we learned how to clean data using preprocessing techniques.
Today we will learn Feature Engineering, which is one of the most important skills in ML

Even the best ML algorithm can not perform well if the features are poor

So we improve the data by creating and selecting better Features

Feature Engineering = improving input variables to make ML models perform better


Part 1  - What is F E
    What do we mean by the word feature?

    A feature is is simply a variable or column in a dataset

    Example dataset:
    Age	Salary	Experience	Purchased

    Here:
        Age -> feature
        Salary → feature
        Experience → feature
        Purchased → target variable


    Feature Engineering means:
        Creating new features
        Transforming existing features
        Selecting useful features

    Goal:
        Improve model accuracy and performance.


    Real-world Example

        Suppose dataset contains:
            Date
            12-03-2024

            This feature may not be useful directly

            We can create new features
                Month
                Day
                Weekend or weekday

                These new columns help models learn patterns

            This process is called feature engineering




Part 2 – Feature Extraction
    Feature extraction means creating new features from existing data
    Example:
        Original dataset:
        | Height | Weight |

        We can create new feature:
            BMI = Weight / Height²


        New dataset:
        | Height | Weight | BMI |

        BMI gives better health insight.


    Another Example (Text Data)

        Sentence:
        "I love machine learning"

        We convert text → numbers.

        Example techniques:
            Bag of Words
            TF-IDF
            Word embeddings

            These convert text into numerical features.

    Example (Image Data)
        Image features may include:
            edges
            colors
            shapes

        Feature extraction is important for complex data like text, audio, and images.


Part 3 - Feature Selection Methods
    Sometimes datasets contain too many features

    Dataset with 200 columns

    But maybe only 20 are useful.

    Too many features cause problems:
        Slower training
        Overfitting
        Higher computation

    Solution:
        Feature selection.
        Feature selection = choosing most important features.

    Three Types of Feature Selection
        Filter Methods
            Features are selected using statistical tests.

        Examples:
            Correlation
            Chi-square test
            Mutual information

            Example:

                If two features are highly correlated:
                Salary
                Income

                We may keep only one.

    Wrapper Methods

        Use machine learning models to test feature combinations.

        Example:
            Forward selection
            Backward elimination

        But these methods are computationally expensive.

    Embedded Methods

        Feature selection happens during model training.

        Example algorithms:
            Decision Trees
            Random Forest

            These models automatically identify features
        
        Feature engineering includes feature extraction and feature selection to improve model performance

Part 4 – Dimensionality Reduction
    What happens if a dataset has 1000 features?        
        Problems:
            Slow computation
            Overfitting
            Hard visualization

        Solution:

Dimensionality Reduction.

Explain:

Dimensionality reduction reduces the number of features while keeping important information.

Principal Component Analysis (PCA)
    PCA is one of the most popular dimensionality reduction techniques.
    PCA transforms original features into new features called principal components
        These components capture maximum variance in the data.

    Example:
        Dataset:
            Height
            Weight
            Age

        PCA may convert them into:
            PC1
            PC2            

    These represent most of the information.

    Benefits:

        Reduces number of features
        Removes correlation
        Faster ML training            

        2D data → reduced to 1D
        100 features → reduced to 10

        But still retains most information

Part 5 - Feature Pipelines in Spark
    In real projects, preprocessing and feature engineering involve many steps.

    Example pipeline:
        Handle missing values
        Encode categorical variables
        Scale features
        Train model


    Instead of writing many separate steps, Spark provides ML Pipelines.

    Define:
        Pipeline = sequence of data processing stages.

    Example pipeline stages:
        StringIndexer
        OneHotEncoder
        VectorAssembler
        Machine Learning model

    Pipeline makes ML workflow:
        organized
        reusable
        scalable

Part 6 – Hands-on: Building ML Pipeline in Spark

Now we will create a simple Spark ML pipeline.

Example dataset:
    students.csv
    id,name,age,marks,city
    1,Amit,20,80,Mumbai
    2,Riya,21,90,Pune
    3,Karan,22,70,Delhi
    4,Neha,23,85,Mumbai


    Prepare features for ML.

    Step 1 – Create Spark Session
        from pyspark.sql import SparkSession
        spark = SparkSession.builder.appName("MLPipeline").getOrCreate()

    Step 2 – Load Data
        df = spark.read.csv("students.csv", header=True, inferSchema=True)
        df.show()    

    Step 3 – Convert Category to Number
        from pyspark.ml.feature import StringIndexer
        indexer = StringIndexer(inputCol="city", outputCol="city_index")

    Step 4 – Combine Features
        from pyspark.ml.feature import VectorAssembler

        assembler = VectorAssembler(
            inputCols=["age","marks","city_index"],
            outputCol="features"
        )

    Step 5 – Build Pipeline
        from pyspark.ml import Pipeline

        pipeline = Pipeline(stages=[indexer, assembler])
        model = pipeline.fit(df)

        df_transformed = model.transform(df)
        df_transformed.show()
    
        Now dataset contains features column used for machine learning.