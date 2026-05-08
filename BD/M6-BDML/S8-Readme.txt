Yesterday we learned Logistic regression for classification
Today we will learn another powerful and intuitive algorithm - Decision Trees

Decision Trees are widely used because they are:
    Easy to understand
    Easy to visualize
    Work well with both small and large datasets

Part 1 - Decision Tree Algorithm
    Suppose you want to decide whether to play cricket or not

    Conditions:
        Weather = Sunny / Rainy
        Temperature = Hot / Cold

    Decision Tree:
                Weather
               /       \
            Sunny     Rainy
             /           \
          Play?         Don't Play

    A Decision Tree is a flowchart-like structure.          


Key Components
    1. Root Node
    2. Decision Node
    3. Leaf Node

How Decision Tree Works
    Select Best feature
    Split dataset based on Conditions    
    Repeat for subsets
    Stop when data is pure or no features left

    Goal = separate data into correct classes

Part 2 - Gini Index & Entropy
    To build a decision tree, we must decide:
        which feature should be used for splitting?
        We use impurity measures

    1. Gini Index
        Formula
            Gini = 1 − (p₁² + p₂²)

        Measures impurity of dataset

        Lower Gini = better split

        Example:
            if dataset has:
                50% Yes
                5o% No

                Gini = high -> bad split

            if dataset has:
                100% Yes
                Gini = 0 -> Perfect split

    2. Entropy ?
        Entropy = measure of randomness

        High entropy -> mixed data
        Low entropy -> Pure data

        Example:
            Data	            Entropy
            50% Yes, 50% No	    High
            100% Yes	           0


    Information Gain
        Decision Trees choose feature with highest information gain
        Feature that reduces impurity the most


Part 3 - Overfiting and Pruning
    What happens if we make tree too deep ?
    Tree memorizes data -> performs poorly on new data
    This is called: Overfiting


    Example:
        Tree becomes too complex:
            Many branches
            Memorizes training data
            Poor generalization

        Solution: Pruning
        Pruning = cutting unnecessary branches

    Types of Pruning
        1. Pre-pruning
            Stop tree growth early
            Example: max depth limit

        2. Build full tree -> Remove weak branches


        Pruning helps:
            Reduce Overfiting
            improve model performance

        
        What is overfitting?
            Model performs well on training data but poorly on new data
            

Part 4 – Implementing Decision Trees in Spark
    Now we use:
        Apache Spark
        Apache Spark MLlib

        Example Dataset:
        customer_purchase.csv
        age,salary,bought
        22,25000,0
        35,60000,1
        40,80000,1
        28,35000,0
        45,90000,1

        Start Spark
            from pyspark.sql import SparkSession
            spark = SparkSession.builder.appName("DecisionTreeExample").getOrCreate()

        Load Data
            df = spark.read.csv("customer_purchase.csv",header=True, inferSchema=True)
            df.show()

        Feature Vector
            from pyspark.ml.feature import VectorAssembler

            assembler = VectorAssembler(
                inputCols=["age","salary"],
                outputCol="features"
            )

            df = assembler.transform(df)
            data = df.select("features","bought")

        Train-Test Split
            train_data, test_data = data.randomSplit([0.8,0.2])

        Train Decision Tree Model
            from pyspark.ml.classification import DecisionTreeClassifier

            dt = DecisionTreeClassifier(
                featuresCol="features",
                labelCol="bought"
            )

            model = dt.fit(train_data)

Step 6 – Predictions
    predictions = model.transform(test_data)
    predictions.show()


1. What type of algorithm is a Decision Tree?

A) Regression only
B) Classification only
C) Both classification and regression
D) Clustering

2. The topmost node in a Decision Tree is called:

A) Leaf node
B) Root node
C) Branch node
D) Parent node

3. The final output nodes of a Decision Tree are called:

A) Root nodes
B) Decision nodes
C) Leaf nodes
D) Edge nodes

4. Decision Trees are mainly used for:

A) Data storage
B) Decision making and prediction
C) Data visualization
D) Networking

5. Which of the following is used to measure impurity?

A) Accuracy
B) Precision
C) Gini Index
D) Recall

6. What does a low Gini Index indicate?

A) High impurity
B) Low impurity (pure data)
C) Random data
D) No data

7. Entropy measures:

A) Data size
B) Data speed
C) Data randomness
D) Data storage

8. If a dataset is perfectly pure, entropy is:

A) 1
B) 0
C) -1
D) Infinity

9. What is Information Gain?

A) Increase in data size
B) Reduction in impurity
C) Increase in entropy
D) Data duplication

10. Decision Trees select splits based on:

A) Maximum entropy
B) Minimum information
C) Maximum information gain
D) Random selection

11. Overfitting occurs when:

A) Model is too simple
B) Model performs well on new data
C) Model memorizes training data
D) Model has no data

12. Which model is more prone to overfitting?

A) Linear Regression
B) Logistic Regression
C) Decision Tree
D) K-Means

13. Pruning is used to:

A) Increase tree depth
B) Remove unnecessary branches
C) Add more features
D) Duplicate data

14. Pre-pruning means:

A) Cutting tree after training
B) Stopping tree growth early
C) Deleting dataset
D) Random pruning

15. Post-pruning means:

A) Stop before training
B) Stop during training
C) Remove branches after full tree is built
D) Avoid training

16. Decision Trees can handle:

A) Only numeric data
B) Only categorical data
C) Both numeric and categorical data
D) No data

17. A Decision Tree is considered:

A) Black-box model
B) Transparent/Explainable model
C) Random model
D) Deep learning model

18. Which of the following is TRUE?

A) Decision Trees cannot handle non-linear data
B) Decision Trees are always accurate
C) Decision Trees can model non-linear relationships
D) Decision Trees do not split data

19. In Spark, Decision Tree is available in:

A) Spark SQL
B) Spark Core
C) MLlib
D) Hadoop

20. Decision Trees work like:

A) Mathematical equation
B) Flowchart of decisions
C) Neural network
D) Database