Source to Target Mapping

Learning Goal   
    Read Mapping Documents
    Understand Source-To-Target relationships
    Analyze Data Flow
    Identify Transformations
    Create Mapping Sheets
    Perform ETL Validation using Mapping Documents



If i give you:
    Source Table
    Target Table

    Can you validate data immediately ?

    We need to know:
        Which source column goes to which target column ?
        What transformations are applied ?
        What business rules exist

    That information comes from:
        Source to Target Mapping Document


What is Source-To-Target Mapping ?
    Source-To-Target Mapping is a document that defines:
        Source Table
            Source Column
                Transformation rule 
                    Target Column

    
    Real Project Flow
        BRD
        Mapping Document
        ETL Development
        ETL Testing

    Without Mapping Document:
        Tester cannot validate data properly

    
    Who Create Mapping Document ?
        ETL Developer
        Data Architect
        ETL Architect

    Reviewed by:
        BA
        ETL Tester

    
Why Mapping Document is important ?
    Source: First_Name = Amit
    Target: Customer_Name = AMIT
    is this correct ?
    Depends on MD
    if mapping says:
        UPPER(First_Name)

        THEN : Correct
        OTHERWISE: DEFECT
    

Mappin Document Structure
    Typical Mapping Sheet:

    S T         SC          Transformation   TTable                 TC
    Customer    Cust_ID     Direct           Customer_Dim           Customer_ID
    Customer    First_Name  UPPER()          Customer_Dim       Customer_Name
    Customer    Email       Direct           Customer_Dim       Email_Address

    Which Column becomes Customer_Name ?
        First_Name

    Transformation: UPPER()
    
    Target: Customer_Name



Hands-On Example
    Source Table
        Customer
            Cust_ID	First_Name	Email
            101	Amit	amit@gmail.com
            102	Priya	priya@gmail.com

    Mapping Document
        Source Column	Transformation	Target Column
        Cust_ID	Direct	Customer_ID
        First_Name	UPPER()	Customer_Name
        Email	Direct	Email_Address

    Expected Target Data
        Customer_ID	Customer_Name	Email_Address
        101	AMIT	amit@gmail.com
        102	PRIYA	priya@gmail.com

    Tester Validation

        Question:
            Source:
                Amit

            Target:
                AMIT

            Pass or Fail?
                Pass

Data Flow Analysis
    What is Data Flow Analysis ?
    Understanding how dta moves ?

    Customer Source System
        Staging Table
            ETL Process
                Data Warehouse
                    Reports

    Tester should Understand:
        Source Location
        Staging Area
        Transformation
        Target Location

    Example Data Flow
        CRM System
            Customer_STG
                Customer_Dim
                    Power BI Report

        Where will tester validate transformed data ?
        Customer_Dim

Common Transformations
    1. Upper Case Transformation
    2. Direct
    3. Concatenation
    4. Date Conversion

ETL Tester responsibilities
    Tester Validates:
        Column Mapping
        Source Column to Target Column
        Transformation Logic
            UPPER()
            TRIM()
            CONCAT()
            DATE FORMAT



            Hands-On Activity
Create Mapping Sheet

Requirement:

Employee Data Load

Source Table:

Employee_Source

Source Column
EmpID
FirstName
LastName
Salary

Target Table:

Employee_Target

Target Column
Employee_ID
Employee_Name
Salary
Solution Mapping Sheet
Source Column	Transformation	Target Column
EmpID	Direct	Employee_ID
FirstName + LastName	Concatenate	Employee_Name
Salary	Direct	Salary




Requirement:
    Source:
        Email = " amit@gmail.com "

    Business Rule:
    Remove spaces.

    Question:
        Expected Transformation?


Real ETL Validation Example

    Mapping:
        Source	Transformation	Target
        Salary	Salary * 12	Annual_Salary

    Source: 50000

    Expected Target: 600000

    Question:
        Target contains: 550000

    Pass or Fail?


Mini Exercise
    Requirement:

    Source Columns:
        EmpID
        FirstName
        LastName
        DOB

    Target Columns:
        Employee_ID
        Employee_Name
        Birth_Date

    Question:
        Prepare Mapping Sheet.    





Common Interview Questions
    Q1 Which document is most important for ETL Testing?
        Mapping Document

    Q2 Who creates Mapping Documents?
        ETL Architect / Data Architect / ETL Developer

    Q3 What does Mapping Document contain?
        Source Columns
        Target Columns
        Transformations
        Business Rules

    Q4  Why does tester study Mapping Document?
        To validate source-to-target data movement and transformations.

    Session Summary
        Today we learned:
            Source-to-Target Mapping
            Mapping Documents
            Data Flow Analysis
            Transformation Rules
            Direct Mapping
            Concatenation
            UPPER
            TRIM
            Date Conversion
            Mapping Sheet Preparation