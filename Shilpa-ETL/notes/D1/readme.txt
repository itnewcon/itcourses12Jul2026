Topic: Introduction to ETL Testing & Data Warehousing
    Theory
        What is ETL?
        ETL vs ELT
        What is Data Warehouse?
        OLTP vs OLAP
        ETL Architecture
        Roles & Responsibilities of ETL Tester
        SDLC & STLC in ETL Projects
    Hands-On
        Install database
        Install SQL tools
        Create first database
    Learning Goal
        Understand overall ETL ecosystem.

Learning Objective:
    1. Introduction to ETL
    2. ETL vs ELT
    3. Data Warehouse Concepts
    4. OLTP vs OLAP
    5. ETL Architecture
    6. Roles & Responsibilities of ETL Tester
    7. SDLC & STLC in ETL Projects
    8. Hands-On Installation
    9. Create First Database
    10. Mini Practice        

1. What is ETL?
    ETL stands for:

        Extract
        Transform
        Load
        
    ETL Flow
        Source Systems
            ↓
        Extract Data
            ↓
        Transform Data
            ↓
        Load into Target    


Bank has customer data in multiple systems:
    ATM System
    Internet Banking
    Credit Card System

    Company wants all data in centralized system for reporting

    ETL process does this work.

    Step 1 – Extract
        Data is collected from source systems.
        Examples:
            Oracle Database
            Excel files
            APIs
            SAP
            CRM systems

    Step 2 – Transform
        Data is cleaned and modified.

        Examples:
            Remove duplicates
            Convert lowercase to uppercase
            Calculate totals
            Remove NULL values

    Step 3 – Load

        Clean data is loaded into:
            Data Warehouse
            Reporting database
            Analytics system

    ETL Example
        Excel + Oracle + API
                ↓
            ETL Tool
                ↓
        Data Transformation
                ↓
            Data Warehouse
                ↓
            Reports/Dashboard

Why ETL is Important?
    Without ETL:
        Data is inconsistent
        Reports become incorrect
        Business decisions fail

    ETL ensures:
        Accurate data
        Clean data
        Centralized reporting
        Better analytics



ETL vs ELT
    ETL ?
        Extract → Transform → Load
    
        Transformation happens before loading

    ELT
        Extract → Load → Transform
        Transformation happens after loading

Difference Between ETL and ELT
    ETL	                            ELT
    Transformation before load	    Transformation after load
    Traditional approach	        Modern cloud approach
    Slower for huge data	        Faster for big data
    Uses ETL server	                Uses warehouse power
    Common in old systems	        Common in cloud systems


ETL vs ELT Architecture
    ETL
        Source
            ↓
        ETL Server
            ↓
        Data Warehouse

    ELT
        Source
            ↓
        Data Warehouse
            ↓
        Transformation

Modern ELT Platforms
    Snowflake
    Databricks
    Google Cloud BigQuery

What is Data Warehouse
    A DW is a centralized repository used for:
        Analytics
        Reporting
        Business Intelligence

    A retail company wants:
        Monthly sales reports
        Yearly revenue reports
        Customer trends
        Data Warehouse stores all historical sales data.

    Data Warehouse Architecture
        Source Systems
            ↓
        ETL Process
            ↓
        Staging Area
            ↓
        Data Warehouse
            ↓
        Reports / BI Tools

OLTP vs OLAP
   OLTP 
        Online Trasaction Processing
            Daily operations
            Fast transactions

        ATM transactions
        Online shopping
        Ticket booking

    OLAP    
        Online Analytical Processing
            Reporting
            Analytics
            Decision making

            Monthly sales report
            Profit analysis
            Trend analysis

    OLTP vs OLAP Comparison
        OLTP	                OLAP
        Operational data	    Analytical data
        Current data	        Historical data
        Fast inserts/updates	Complex queries
        Normalized tables	    Denormalized tables
        Used by applications	Used by analysts 



ETL Architecture
    Copmonents
        Data comes from:
            ERP
            CRM
            Databases
            Excel
            APIs


        Statging Area
            Temporary storage area
                Used for cleaning data, intermediate processing

        Transformation Layer
            Business rules applied
                Currency conversion
                Duplicate removal
                Aggregation

            Data Warehouse
                Final centralized storage

            Reporting Layer
                User by:
                    PBI
                    Tableau
                    Excel
                    Business Users

            ETL Tools used in industry
                Talend for open studio
                Databricks
                Snowflake

Roles and Responsibilities
    Read Business requirements
    Understand mapping documents

    SQL Validation
        validate:
            Record counts
            Duplicates
            NULL values
            Transformations

    Data Validation
        Compare:
            Source Data
            Target Data

    Test Case Creation
        Test scenarios
        Test cases
        Validation documents

    Defect Reporting 
        Log issues in:
            Jira

    Daily Activities
        Requirement Analysis
                ↓
        SQL Query Writing
                ↓
        Data Validation
                ↓
        Defect Reporting
                ↓
        Status Reporting


    Skills Required for ETL Tester
        SQL
        ETL Concepts
        DW knowledge
        Analytical thinking
        Communication
        UNIX basics

SDLC and STLC in ETL Projects

    SDLC
        Software Development Life Cycle

        Phases:

            Requirement
                ↓
            Design
                ↓
            Development
                ↓
            Testing
                ↓
            Deployment
                ↓
            Maintenance  

    STLC
        Software Testing Life Cycle

        Phases:

            Requirement Analysis
                ↓
            Test Planning
                ↓
            Test Case Creation
                ↓
            Environment Setup
                ↓
            Test Execution
                ↓
            Defect Reporting
                ↓
            Test Closure

    ETL Testing Lifecycle
        Requirement Documents
                ↓
        Mapping Documents
                ↓
        ETL Development
                ↓
        ETL Testing
                ↓
        Data Validation
                ↓
        Reporting            


Hands-On Session
    Install Database
        MySQL / Microsoft SQL Server

    Install SQL Tool
        DBeaver
            or
        SSMS

            