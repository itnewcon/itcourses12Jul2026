Data Governance

Learning Objectives:
    What is Data Governance?
    Why companies need governance?
    Metadata Management
    Data Lineage
    Data Catalog Concepts   

    You will understand,
        How companies manage thousands of datasets
        How they know where data comes from
        How they track data movement
        How business users find datasets
        How governance tools work




100 Databases
500 Tables
1000 ETL Jobs
200 Dashboards

where did this sales report come from ?
nobody knows.

Which tables contains customer data?
nobody knows

If I delete this table, what breaks?
nobody knows

Solution: Data Governance
    Managing data properly across an organization.

    Governance helps answer:
        Where data comes from?
        Who owns it?
        Who can access it?
        Is it trustworthy?
        Where is it used?

    Imagine a library.
    Without governance:
        Books everywhere
        no labels
        no catalog
        no tracking

    Finding a book takes hours

    With governance:
        Book id
        Category
        Author
        Location
        Tracking

        Finding a book takes seconds
        Data governance does the same thing for data

    Why Data Governance is Important?

        Benefit	    Description
        Trust	    Data becomes reliable
        Compliance	Meets regulations
        Discovery	Easy to find data
        Ownership	Clear responsibility
        Security	Access control
        Auditing	Track usage

Suppose company has:
    Customer Database
    Sales Database
    Inventory Database
    Marketing Database

Without governance:
    Business user asks:
        Which table contains customer email?

    Data team spends hours searching
    With governance:
        Search catalog
        Answer found immediately

Part 2 - Metadata Management
    What is metadata?
        Metadata means Data about data

    Customer table:
        CustomerID	Name	City
        1	John	Mumbai    

    metadata describes the table:

    Property        Value
    Table Name      customers
    rows            100000
    Ownership       Data Team
    Created Date    2025
    Database        SalesDB

    this information is metadata

    Note:
        Actual Data = Customer records
        MetaData = Information about customer records

    File:
        sales.csv

    Contents:
        OrderID,Amount
        101,500
        102,700


    Metadata:
        File Name: sales.csv
        Size: 2 MB
        Created: Today
        Owner: ETL Team

Why Metadata Matters?

    Without metadata:
        table_123
        table_456
        table_789
    Nobody knows what they contain.

    With metadata:
        customers
        sales
        orders
        payments

    Everything becomes understandable.    

Hands-On Example:

Create:

    customer_table = {
        "table_name": "customers",
        "owner": "Data Team",
        "rows": 10000,
        "database": "salesdb"
    }

    print(customer_table)

    Run: python metadata_demo.py
    {
    'table_name': 'customers',
    'owner': 'Data Team',
    'rows': 10000,
    'database': 'salesdb'
    }

    This is simple metadata.

Part 3 - Data Lineage
    Tracking where data came from and where it goes.

     Sales Report shows:
        Revenue = ₹50,00,000   

    Management asks:
        How was this calculated?

    Lineage gives answer.

    Raw Sales File
       ↓
    ETL Process
        ↓
    Sales Table
        ↓
    Power BI Dashboard
        ↓
    Management Report

    This path is lineage.


CSV File -> PySpark ETL -> Data Warehouse -> PowerBI Dashboard
Lineage tracks entire flow


Why Lienage Important ?
    Suppose:
     sales.csv

    gets corrupted

    which reports are impacted ?
    lineage tells us immediately


        lineage = [
            "sales.csv",
            "ETL Pipeline",
            "sales_table",
            "Power BI Dashboard"
        ]

        for step in lineage:
            print(step)

        sales.csv
        ETL Pipeline
        sales_table
        Power BI Dashboard

        This is a simple lineage chain.



    SAP
    ↓
    Kafka
    ↓
    Spark
    ↓
    Delta Lake
    ↓
    Databricks
    ↓
    Power BI

    Large companies automatically track this.



Part 4 – Data Catalog Concepts
    What is Data Catalog?
    Data Catalog means:
        Google Search for company data.

    Problem Without Catalog

    Business asks:
        Where is customer data?    

    Team searches:
        Database 1
        Database 2
        Database 3
        Database 4

    With Catalog

        Search:
        customer

        Immediately find:
            customers table
            customer_history table
            customer_feedback table


    Example

    Think of:
    Amazon Product Search

    You search:
    Laptop
    Products appear.
    
    Data catalog works exactly the same way.

What Catalog Stores?
    Catalog stores:
        Information
        Table Name
        Description
        Owner
        Columns
        Tags
        Metadata
        Lineage
        Business Definitions    


    Table Name:
    customers

    Description:
    Stores customer information

    Owner:
    Data Engineering Team

    Columns:
        customer_id
        name
        city
        email


Why Catalog Important?
    Benefits:
        Easy search
        Better collaboration
        Faster discovery
        Improved governance
        Business-friendly



End-to-End Governance Example
    Imagine company receives:
    orders.csv

    Step 1
    Metadata captured:
        File Name
        Owner
        Size
        Columns

        ↓

    Step 2
        ETL processes file.
        ↓

    Step 3
    Lineage recorded:
        orders.csv
        ↓
        Spark Job
        ↓
        orders_table
        ↓
        Dashboard

        ↓

    Step 4
        Catalog updated.

        Users can search:
        orders

        and find dataset instantly.

Governance Lifecycle
    Create Data
        ↓
    Capture Metadata
        ↓
    Track Lineage
        ↓
    Catalog Dataset
        ↓
    Govern Access
        ↓
    Monitor Usage

Mini Hands-On Project
    Goal
        Build simple metadata catalog.

    Create:

        datasets = [
            {
                "name": "customers",
                "owner": "Data Team",
                "rows": 10000
            },
            {
                "name": "orders",
                "owner": "ETL Team",
                "rows": 50000
            }
        ]

        for dataset in datasets:
            print(dataset)

    Run:
        python catalog_demo.py

    Output:

        {'name': 'customers', 'owner': 'Data Team', 'rows': 10000}
        {'name': 'orders', 'owner': 'ETL Team', 'rows': 50000}

        This mimics a tiny catalog.


Interview Questions
    Q1. What is Data Governance?
    Managing data quality, ownership, security, and usage across an organization.

    Q2. What is Metadata?
    Data about data.

    Example:
        table name
        owner
        row count
        creation date
    
    Q3. What is Data Lineage?
    Tracking data movement from source to destination.

    Q4. What is Data Catalog?
    Searchable inventory of company datasets.

    Q5. Why Governance Important?
        Trustworthy data
        Compliance
        Discoverability
        Ownership
        Security



Data Governance MCQs
    Q1. What is Data Governance?
        A. Writing Python code
        B. Managing data across an organization
        C. Creating dashboards
        D. Installing databases

    Q2. What is Metadata?
        A. Data backup
        B. Data visualization
        C. Data about data
        D. Data encryption

    Q3. Which of the following is an example of metadata?
        A. Customer Name
        B. Customer Address
        C. Table Owner
        D. Order Amount

    Q4. Data Lineage helps answer which question?
        A. Who created Python?
        B. Where data came from and where it goes
        C. How to install Spark
        D. How to write SQL

    Q5. Which of the following represents data lineage?
        A.
        CSV → ETL → Data Warehouse → Dashboard

        B.
        Python → Java → C++

        C.
        CPU → RAM → Disk

        D.
        Keyboard → Monitor

    Q6. What is a Data Catalog?
        A. Programming language
        B. Database engine
        C. Searchable inventory of datasets
        D. Cloud storage

    Q7. Why do organizations use Data Catalogs?
        A. To find datasets easily
        B. To increase internet speed
        C. To install software
        D. To replace databases

    Q8. Which information is typically stored in a Data Catalog?
        A. Dataset Owner
        B. Table Description
        C. Metadata
        D. All of the Above

    Q9. Which of the following is NOT a benefit of Data Governance?
        A. Better data discovery
        B. Improved trust
        C. Increased confusion
        D. Compliance support

    Q10. What does Data Lineage track?
        A. Employee attendance
        B. Data movement through systems
        C. Printer usage
        D. CPU utilization

    Q11. Which of the following is a metadata attribute?
        A. Table Name
        B. Owner
        C. Row Count
        D. All of the Above

    Q12. Which tool is commonly used for metadata and lineage management?
        A. Notepad
        B. Apache Atlas
        C. Paint
        D. Calculator

    Q13. In a governance lifecycle, what usually comes after data creation?
        A. Delete data
        B. Capture metadata
        C. Shutdown database
        D. Install software

    Q14. Why is Data Lineage important?
        A. To understand data dependencies
        B. To identify impacted reports
        C. To trace data flow
        D. All of the Above

    Q15. Which statement best describes a Data Catalog?
        A. Google Search for company data
        B. Antivirus software
        C. Network switch
        D. Operating system











Answers
Question	Answer
Q1	B
Q2	C
Q3	C
Q4	B
Q5	A
Q6	C
Q7	A
Q8	D
Q9	C
Q10	B
Q11	D
Q12	B
Q13	B
Q14	D
Q15	A