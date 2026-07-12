Requirement Analysis (ETL Testing)

Learning Goal
    Understand Business Requirements
    Read BRD Documents
    Read SRS Documents
    Understand Mapping Documents
    Analyze ETL Requirements
    Convert Requirements into Test Scenarios

What should do a tester do first ?
    A. Execute ETL Job
    B. Write SQL Query
    C. Understand Requirements

Wrong Requirement Understanding
=
Wrong Testing
=
Defects Missed

Real Project Flow
    Business Team
        Business Analyst (BA)
            BRD Created
                SRS Created
                    Mapping Document Created
                        Development Team
                            Testing Team

ETL Tester studies all these documents before testing starts

What Does an ETL Tester Analyze?
    1: BRD - Business Requirement Document
    2. SRS - Software Requirement Specification
    3. Mapping Document - Source to Target Mapping
    4. Data Flow Diagram - How data moves
    5. Business Rules - Transformation Logic

Part 1 : BRD
    Created By:
        Business Analyst BA
        Product Owner
        Business Team

    Purpose
        What Business wants (not technical)


    Example:
        Business Requirement:
            Customer information from CRM system
            must be loaded into Data Warehouse daily

        BR:
            Only active customers should be loaded

        BR:
            Duplicate customers should be removed
        
        BRD focuses on Business needs

    Bank Requirement:
        Load customer data every night
        Exclude inactive customers
        Customer email should not be NULL

    Tester reads and notes:
        Business Rules:
            Daily Load
            Active Customer Only
            KYC Mandatory


Part 2 - SRS
    What is SRS ?
        SRS stands for :
            BA
            System Analyst
            Solution Architect

    Purpose:
        How system will implement requirement

        Technical Document

    BRD says:
        Load active customers

    SRS says:
        Customer_Status='A'
        means active customer

    
    BRD says:
        email Mandatory
    SRS:
        reject records where email is NULL

    
    BRD      vs       SRS
    Business View     Technical View
    What              How
    BA                BA + Architect
    NT                T



Part 3 - Mapping Document - important for ETL Testers 
What is MD ?
    ETL Architect, Developer, Data Architect
    Reviewd by:
        BA and Tester

    Purpose:
        Source Column  -> Transformation -> Target Column

    Mapping Document

    Customer        Cust_ID      Customer_ID
    Customer        First_Name   Customer_Name
    Customer        Email        Email_Address


    Source:
    First_Name
    Rahul

    Target:
    Customer_Name
    RAHUL

    Transformation:
        UPPER(First_Name)

    Mapping Document records this rule


    Tester Validation
        Source: Rahul

        Expected: RAHUL

        Tester verifies Transformation


Data Flow Understanding
    How does data move ?
        CRM Database
            Staging Area
                ETL Process
                    Data Warehouse
                        Reports

    Tester must Understand complete flow


Busines Rules
    Rule provided by:
        Busines Users
        Product Owners
        BA

    1. Only Active Customers
    2. Age must be greater than 18
    3. Salary can not be negative
    4. Duplicate customers not allowed


Requirement:
    Load Employees into warehouse
    R Only Active Employees
    R Salary > 0
    R Department Mandatory

    What Busines rules exist ?


Hands-On Requirement Analysis
    Sample Requirement Document

    Busines Requirement:
        Daily Employee Data Load

        Source:
            HR System

        Target: 
            Data Warehouse

        Busines Rules:
            1. Active
            2. Salary > 0
            3. Department can not be null
            4. Employee email must be unique
            5. Duplicate employees should be removed.

Activity 1
Question:
Identify Source System.

Answer:

HR System

Activity 2
Question:
Identify Target System.

Answer:

Data Warehouse
Activity 3
Question:
Identify Business Rules.

Answer:
    Active Employees Only
    Salary > 0
    Department Mandatory
    Unique Email
    No Duplicate Employees

Real ETL Tester Workflow
    Receive BRD
        ↓
    Read BRD
        ↓
    Read SRS
        ↓
    Study Mapping Document
        ↓
    Understand Business Rules
        ↓
    Create Test Scenarios
        ↓
    Create Test Cases
        ↓
    Execute Testing


In an ETL project, the flow is usually:

Business User
      ↓
Business Analyst (BA)
      ↓
BRD / SRS / Mapping Document
      ↓
ETL Tester
      ↓
Test Scenarios
      ↓
Test Cases
      ↓
Test Execution

Interview Questions
    Q1 Who creates BRD?
    Answer:
    Business Analyst

    Q2 Who creates Mapping Document?
    Answer: ETL Architect / ETL Developer / Data Architect

    Q3 Which document is most important for ETL Testing?
    Answer: Mapping Document

    Q4 Where do business rules come from?
    Answer: Business Users and Business Analysts

Mini Exercise
    Requirement:
        Customer Data Load
        Only Active Customers.
        Customer ID cannot be NULL.
        Duplicate Customers must be removed.
        Load data every day.

    Question:
    Create 4 Test Scenarios.

    Answer:
        Verify Active Customers Loaded
        Verify Customer ID Not NULL
        Verify Duplicates Removed
        Verify Daily Data Load
        Session Summary

Today we learned:
    BRD
    SRS
    Mapping Documents
    Business Rules
    Data Flow Understanding
    Requirement Analysis
    Test Scenario Creation


The ETL Tester studies:
    BRD
    SRS
    Mapping Document
    Business Rules
    Data Flow Diagram

Then creates Test Scenarios.    
    BA → Gives Requirements
    ETL Developer → Builds ETL
    ETL Tester → Creates Test Scenarios & Test Cases
    QA Lead → Reviews
    Business User → Performs UAT

    