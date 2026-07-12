DataFrame Transformations

Learning Goal
    Select required columns from a DataFrame
    Filter rows based on conditions
    Create new columns using withColumn()
    Remove unwanted columns using drop()
    Build a simple data transformation pipeline
    Understand how DataFrame transformations are executed in Spark
    Prepare data for analytics, reporting, and machine learning


Recap of Day 14
Yesterday we learned:
    ✔ Reading CSV Files
    ✔ Reading JSON Files
    ✔ Header Option
    ✔ Infer Schema
    ✔ Loading External Datasets
    ✔ Sales Dataset Project

Today we will learn how to transform data using PySpark DataFrames.

Part 1 — What are DataFrame Transformations?
    A transfromation modifies an existing DataFrame and returns a new DataFrame

    Select required columns
    Filter records
    Add new columns
    Remove columns
    Rename columns
    Join DataFrame

PySpark DataFrames are immutable.
This means the original DataFrame is never modified.    

Original DataFrame
    ID	Name	Salary	Department
    101	Rahul	50000	IT
    102	Amit	60000	HR
    103	Neha	70000	Finance
↓
Transform
↓
New DataFrame




Part 2 — select()
    Used to select required columns.

    Syntax
        df.select("column_name")
    
    Example
        employees = [
            (101,"Rahul","IT",50000),
            (102,"Amit","HR",60000),
            (103,"Neha","Finance",70000)
        ]

    columns = ["emp_id","name","department","salary"]

    df = spark.createDataFrame(employees, columns)

    df.show()
    
    Select One Column
    df.select("name").show()

    Output

    +------+
    |name  |
    +------+
    |Rahul |
    |Amit  |
    |Neha  |
    +------+

Select Multiple Columns
    df.select(
        "name",
        "salary"
    ).show()



Hands-On 1
    Display:
        Employee Name
        Salary




Part 3 — filter()

    Used to filter rows.

    Syntax
        df.filter(condition)
    Example

    Salary greater than 60000

    df.filter(
        df.salary > 60000
    ).show()
    
    Output
    +------+-----+----------+------+
    |emp_id|name |department|salary|
    +------+-----+----------+------+
    |103   |Neha |Finance   |70000 |
    +------+-----+----------+------+

Multiple Conditions
    df.filter(
        (df.salary >= 60000) &
        (df.department == "HR")
    ).show()


Using where()

    where() works exactly like filter().

    df.where(
        df.department == "IT"
    ).show()

Hands-On 2
    Display:
        Employees
        Salary greater than 50000



Part 4 — withColumn()

    Used to:

    Create new columns
    Modify existing columns
    Syntax
        df.withColumn(
            "new_column",
            expression
        )


    Example 1

Add Bonus Column
    from pyspark.sql.functions import col
    df_bonus = df.withColumn(
        "bonus",
        col("salary") * 0.10
    )
    df_bonus.show()

    Output
        +------+-----+----------+------+------+
        |emp_id|name |department|salary|bonus |
        +------+-----+----------+------+------+
        |101   |Rahul|IT        |50000 |5000  |
        |102   |Amit |HR        |60000 |6000  |
        |103   |Neha |Finance   |70000 |7000  |
        +------+-----+----------+------+------+


Example 2
    Add Annual Salary

    from pyspark.sql.functions import col
    df = df.withColumn(
        "annual_salary",
        col("salary") * 12
    )
    df.show()

Hands-On 3
    Create:
        Tax Column
        Tax = Salary × 5%


Hands-On Project
    Customer Transformation Pipeline

    Step 1
        Create Customer Data

        customers = [
            (101,"Rahul","Pune",50000),
            (102,"Amit","Mumbai",60000),
            (103,"Neha","Delhi",70000),
            (104,"Priya","Pune",80000)
        ]

    Step 2
        Create DataFrame
            columns = [
                "customer_id",
                "customer_name",
                "city",
                "purchase_amount"
            ]

            df = spark.createDataFrame(
                customers,
                columns
            )

    Step 3
        Display Data
        df.show()
    Step 4

        Filter Customers
        Purchase Amount > 60000
        filtered_df = df.filter(
            df.purchase_amount > 60000
        )
        filtered_df.show()

    Step 5
        Select Required Columns

        selected_df = filtered_df.select(
            "customer_name",
            "purchase_amount"
        )

        selected_df.show()
    Step 6
        Add Discount Column
            Discount = 10%
            from pyspark.sql.functions import col
            final_df = selected_df.withColumn(
                "discount",
                col("purchase_amount") * 0.10
            )
            final_df.show()
            
    Step 7
        Drop Unwanted Column
            final_df = final_df.drop("discount")
            final_df.show()

Complete Pipeline
    from pyspark.sql.functions import col

    result = (

        df

        .filter(col("purchase_amount") > 60000)

        .select("customer_name", "purchase_amount")

        .withColumn(

            "discount",

            col("purchase_amount") * 0.10

        )

    )

    result.show()

Real Industry Workflow
    CSV File
    ↓
    Read into DataFrame
    ↓
    Filter Invalid Records
    ↓
    Select Required Columns
    ↓
    Create New Business Columns
    ↓
    Remove Unnecessary Columns
    ↓
    Load into Delta Lake
    ↓
    Snowflake
    ↓
    Power BI Dashboard

Best Practices
    ✔ Select only the required columns.
    ✔ Filter data as early as possible to reduce processing.
    ✔ Use withColumn() for calculated fields.
    ✔ Drop unnecessary columns before writing output.
    ✔ Chain transformations for clean, optimized code.

Mini Assignments

Assignment 1
    Create Employee DataFrame.

    Perform:
        Select Name and Salary
        Filter Salary > 55000
        Add Bonus Column

Assignment 2
    Create Product DataFrame.

    Perform:
        Filter Price > 1000
        Add GST (18%)
        Drop Product ID

Assignment 3
    Create Student DataFrame.

    Perform:
        Select Name and Marks
        Add Result Column (Pass/Fail based on Marks ≥ 40)
        Display Final DataFrame

Interview Questions
Q1. What is a DataFrame transformation?
Q2. What does select() do?
Q3. What is the difference between filter() and where()?
Q4. What is withColumn() used for?
Q5. What does drop() do?
Q6. Why are DataFrames called immutable?
Q7. Why should transformations be chained?






