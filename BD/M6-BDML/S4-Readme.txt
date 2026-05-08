Data Processing

Before we apply ML on data, we must clean and prepare the data
This process is called Data Processing

Real-world data is never clean.

it may contain:
    Missing values
    Duplicate records
    Incorrect data
    Different scales
    Text categories

    If we train models on dirty data -> results become inaccurate

    So preprocessing is a very important step in DS and BigData Analytics

Part 1 - Data Cleaning Techniques
    Imagine you collect customer data from a website
    Do you think all entries will be correct? No

    Missing values
    Duplicate records
    Incorrect data
    Different formats
    Noise in data

    Example dataset:

    ID	Name	Age	    Salary
    1	Ravi	25	    50000
    2	Anu	    NULL	60000
    3	John	28	    55000
    3	John	28	    55000

    Problems here:
        Missing value in Age
        Duplicate record
    
    Data cleaning means detecting and fixing these problems.

    Steps of Data Cleaning:
        1. Detect missing values
        2. Remove or fill missing values
        3. Remove duplicate records
        4. Standardize formats
    
Part 2 - Handling Missing Values
    Missing data occurs when some fields are empty or null

    Example:

    ID	Age
    1	25
    2	NULL
    3	30

    What should we do with missing values?

    Method 1 – Remove rows
        If dataset is very large, we can delete rows containing missing values.

        Example:
            Remove row with NULL.
        But warning:
            If many rows are missing → removing them may lose important data.

    Method 2 – Replace with Mean
        Example:
            Ages: 20,25,30,NULL

            Mean= (20,25,30)/3 = 25
            Replace NULL with 25


    Method 3 – Replace with Median
        Better when data contains outliers

        Example:
            10, 12, 15, 1000

        Median: 13.5

        Mean or Median replacement is called Imputation.

Part 3 - Handling Duplicates
    Duplicates happen when same record appears multiple times

    Example:

    ID	Name	Age
    1	Ravi	25
    1	Ravi	25                                

    Problems caused by duplicates:

        Incorrect analysis
        Wrong model training
        Biased results

    Solution:
        Remove duplicate rows
        Example Concept:
            keep only unique records

        In spark we use:
            dropDuplicates()

        This removes repeated rows

Part 4 – Data Normalization & Scaling
    What happens if two features have very different ranges?

    Age	    Salary
    25	    50000
    30	    60000        

    Age range: 20–40
    Salary range: 30000–100000

    ML models may give more importance to large values
    So we scale features

    Normalization
        Normalization converts values between 0 and 1

    New Value = ( Value - Min ) / ( Max - Min )

    Example:
        Salary range:
        30000 - 100000

        if salary = 50000

        Normalized value = (50000 - 30000) / ( 100000 - 30000)
        = 0.28

    Standardization (Scaling)
        Standardization tranforms data using:
            Mean and Std

        Formula: Z = ( X - Mean ) / Standard Deviation

        Result:
            Mean = 0
            Standard deviation = 1
        
        Explain:
            Scaling helps many ML algorithms perform better


Part 5 - Encoding Categorical Variables

    Machine Learning models cannot understand text values

    Example dataset:

    Name	City
    Ravi	Mumbai
    Anu	    Pune
    John	Delhi

    Algorithms can not process words
    So we convert text to numbers

    This process is called encoding.


    Label Encoding:
        Assign numbers to categories

        Example:
            City
                Mumbai
                Pune
                Delhi
            
            Encoding
                Mumbai -> 0
                Pune -> 1   
                Delhi -> 2

        One-Hot Encoding

            Creates new columns.

            Example:

            City	Mumbai	Pune	Delhi
            Mumbai	 1	    0	    0
            Pune	 0	    1	    0
            Delhi	 0	    0	    1

            Explain:

            One-hot encoding avoids false ranking between categories.

Part 6 - Feature transformation
    Sometimes data is skewed or unevenly distributed

    Example:

    Income data:

    1000
    2000
    3000
    100000

    Large values dominate.

    Solution:
        Transform data using mathematical function

    Common Transformations:
        1. Log transformation
        2. Square root transformation
        3. Polynomial Features

    Log Transformation
        Example:

        Original values:

        1000
        10000
        100000

        After log:
            3
            4
            5
        This reduces skewness.

    
    Transformation helps improve model performance.
                

Hands on practical
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import col

    spark = SparkSession.builder \
        .appName("Food Delivery Pipeline Project") \
        .getOrCreate()

    print(" Spark Session Started")

    df = spark.read.csv("students.csv",header=True, inferSchema=True)

    print("Raw Data Loaded")
    df.show()

    # Handle Missing Values
    df = df.fillna({"age":21})
    df.show()

    # Remove duplicates
    df = df.dropDuplicates()
    df.show()

    print("Now the dataset is clean and ready for machine learning.")
    spark.stop()                

    What is data preprocessing?
    Preparing raw data before machine learning.

    Why is scaling important?
    Because features with large values can dominate models.



1. Data preprocessing is mainly performed to:

A) Increase data size
B) Clean and prepare data for analysis
C) Delete all records
D) Convert data into images

2. Which of the following is a common issue in raw data?

A) Missing values
B) Duplicate records
C) Noise in data
D) All of the above

3. Missing values in a dataset are often represented as:

A) NULL
B) NA
C) Blank cells
D) All of the above

4. Which technique replaces missing values with the average value of a column?

A) Median Imputation
B) Mean Imputation
C) Normalization
D) Encoding

5. Median imputation is preferred when:

A) Data has outliers
B) Data is very small
C) Data is always clean
D) Data has no numbers

6. Duplicate records in a dataset can lead to:

A) Incorrect analysis results
B) Improved accuracy
C) Faster computation
D) Smaller dataset size

7. Which Spark function is commonly used to remove duplicate rows?

A) removeRows()
B) dropDuplicates()
C) deleteDuplicates()
D) uniqueRows()

8. Data normalization converts data values into a range of:

A) 0 to 1
B) 10 to 100
C) -100 to 100
D) 1 to 1000

9. The main purpose of scaling data is to:

A) Increase dataset size
B) Make features comparable
C) Remove duplicates
D) Encode categories

10. Standardization transforms data so that:

A) Mean = 1
B) Mean = 0 and Standard Deviation = 1
C) All values become positive
D) Values become integers

11. Machine learning algorithms generally cannot process:

A) Numerical data
B) Structured data
C) Text categories directly
D) Clean data

12. Converting text categories into numbers is called:

A) Data cleaning
B) Encoding
C) Normalization
D) Sampling

13. Which encoding method assigns a unique number to each category?

A) Label Encoding
B) One-Hot Encoding
C) Normalization
D) Scaling

14. One-Hot Encoding creates:

A) New rows
B) New columns for each category
C) Duplicate data
D) Random values

15. Which transformation helps reduce skewness in data?

A) Log transformation
B) Sorting
C) Encoding
D) Filtering


16. Feature transformation is mainly used to:
A) Improve model performance
B) Increase dataset size
C) Remove all data
D) Delete columns

17. Which of the following is a preprocessing step?
A) Data cleaning
B) Data scaling
C) Encoding categorical variables
D) All of the above

18. Which type of data preprocessing removes repeated records?
A) Normalization
B) Encoding
C) Duplicate removal
D) Feature scaling

19. Data preprocessing is performed:
A) Before machine learning model training
B) After prediction
C) After deployment
D) Only in visualization

20. Which library in Spark is commonly used for preprocessing large datasets?
A) Spark SQL
B) Spark MLlib
C) Spark DataFrame API
D) All of the above








