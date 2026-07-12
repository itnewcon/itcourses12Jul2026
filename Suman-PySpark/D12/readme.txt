Databricks Introduction
    
    Understand what Databricks is
    Create a Databricks account
    Navigate the Databricks workspace
    Create and manage Spark clusters
    Create notebooks
    Execute PySpark code in Databricks
    Understand how Databricks simplifies Big Data development

we learned:
    ✔ Apache Spark
    ✔ Spark Architecture
    ✔ Driver
    ✔ Executors
    ✔ Cluster Managers
    ✔ Spark Execution Flow
    Today we move from theory to practice by using Databricks.


Part 1 — What is Databricks?
    Databricks is a cloud-based platform built on Apache Spark.
    It provides:
        Spark Environment
        Notebook Development
        Cluster Management
        Data Engineering
        Data Science
        Machine Learning
        AI Development


Why Databricks?
    Without Databricks:
    You must manually:
        Install Spark
        Configure Hadoop
        Configure Clusters
        Manage Dependencies

    With Databricks:
        ✔ Browser-based Development
        ✔ Managed Spark Clusters
        ✔ Easy Collaboration
        ✔ Built-in Notebooks
        ✔ Integrated AI Tools

Real Industry Usage
    Companies use Databricks for:
        ETL Pipelines
        Data Warehousing
        Streaming Analytics
        Machine Learning
        AI Applications
        Lakehouse Architecture

Databricks Lakehouse Architecture
    Data Sources
    ↓
    Data Lake
    ↓
    Databricks
    ↓
    Delta Lake
    ↓
    Analytics
    ↓
    Power BI

Part 2 — Create Databricks Account
    Step 1
    Open your browser.

    Navigate to:
    Databricks Official Website

Step 2
    Click:
    "Start Free"

    or
    "Try Databricks"

Step 3
    Register using:
    Email Address
        Google Account
    Microsoft Account

Step 4
    Verify your email.

Step 5
    Login to your Databricks Workspace.





Part 3 — Databricks Workspace Overview
    After login you will see:
    Workspace

    Main development area.
    Stores:
        Notebooks
        Folders
        Projects


Compute
    Used to create Spark clusters.
    Catalog
    Used to manage:

        Tables
        Databases
        Data Assets

Jobs
    Used for automation.

Workflows
    Used to schedule pipelines.

Dashboards
    Used for reporting.

Databricks Navigation
    Left Menu:
        Workspace
        ↓
        Catalog
        ↓
        Compute
        ↓
        Jobs
        ↓
        Dashboards


Part 4 — What is a Cluster?
    A Cluster is a collection of machines that execute Spark jobs.

    Cluster Components
        Driver Node
        Worker Nodes

        Driver
        Manages execution.

        Workers
        Process data.

            Example

                Driver
                ↓
                    Worker 1
                    Worker 2
                    Worker 3
                    Worker 4


Create Notebook
    Step 1
        Go to Workspace

    Step 2
        Click:
            Create
            ↓
            Notebook

    Step 3
        Notebook Name
        Example:
        PySpark_Day12
        
    Step 4
        Language

        Select:
            Python

    Cell 1 - RUn
    print("Welcome to Databricks")

    Cell 2 - Create First DataFrame
        data = [
            (1, "Rahul", 50000),
            (2, "Amit", 60000),
            (3, "Neha", 70000)
        ]

        columns = ["id", "name", "salary"]
        df = spark.createDataFrame(data, columns)
        df.show()

Assignment 1
    Create Student DataFrame with:
        Student ID
        Name
        City
        Marks

    Display records.

Assignment 2
    Create Product DataFrame with:
        Product ID
        Product Name
        Price
    Display records.

Assignment 3
    Create Customer DataFrame with:
        Customer ID
        Name
        State
    Count customers.        