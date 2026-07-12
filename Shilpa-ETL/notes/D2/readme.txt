ETL Testing Lifecycle

ETL Testing follows a lifecycle

Requirement Analysis
Test Planning
Test Design
Test Execution
ETL Deliverables
How to create ETL Test Scenarios


Source Database:
    CustomerID	Name	City
    101	        Amit	Pune
    102	        Priya	Mumbai

    company wants to move customer data into Data Warehouse for reporting purposes.

Before loading the data what should we verify ?
    Data is complete
    No records are missing
    Correct Transformation happened
    Target data matches source

This is exactly what ETL Testing does

    Requirement Analysis
        Test Planning
            Test Design
                Test Execution
                    Defect Reporting
                        Test Closure
        
Phase 1 - Requirement Analysis
   What is Requirement Analysis?
        What data is coming ?
        From where ?
        Where will it go ?
        What tranformations are applied ?

    Example:
        Customer names should be converted to uppercase before loading into target

        Source:
            Amit
            Priya
            Rahul

        Target:
            AMIT
            PRIYA
            RAHUL

    
    What Tester Does ?
        Tester studies:
            BRD (Business Requirement Document) [ BA prepared, project needed, data should be processed]
                customers expectations document

                Salary should increase by 10% before loading
                Salary = 1,00,000
                Target = 1,10,000
                This understanding comes from BRD

            Mapping Document
                which source column goes to which target column and what Transformation is applied

        Mapping Document - by ETL Developer, Data Analyst
        Source Column	Target Column	Transformation
        Cust_ID	        Customer_ID	    Direct Mapping
        Name	        Customer_Name	Convert to Uppercase
        Salary	        Net_Salary	    Add 10% Bonus        


        Source Data
            Cust_ID	    Name	Salary
            101	        Amit	10000

        Expected Target Data
            Customer_ID	Customer_Name	Net_Salary
            101	        AMIT	        11000


        What Tester Checks ?
            Tester Identifies:
                Where data starts
                Where transformation happen
                Where data is stored
                Final Destination



    Data Flow Diagram
        DFD shows how data moves from source to target
        ETL flow visual representation

        Orders Database ( data enters source database)
            ETL Process 
                Sales Data Warehouse ( store it )
                    Dashboard PowerBI (Shows reports)

        If data is missing in the dashboard, where should tester investigate ?

    BRD - Business requirements - what Business expects
    Mapping Document - Source to target mapping   how data is transformed
    DFD  - data movement - how data travels through system

    Salary should increase by 10% before loading
    source=10000
    target=11000

    This is requirement analysis

    tester prepares:
        requirement understanding document
        clarification questions
        requirement traceability matrix

    Responsibilities
    Role	                Responsibility
    Business Analyst	    Creates Requirements
    ETL Developer	        Develops ETL Logic
    ETL Tester	            Creates and Maintains RTM
    Test Lead	            Reviews RTM
    Project Manager	        Uses RTM for tracking


Phase 2 - Test Planning
    What is Test Planning
        After understanding requirements, we plan testing activities

        Think of it as planning a trip.

        Before going on vacation what do we decide ?

        in ETL testing we decide:
            What to test
            Who will test
            When to test
            Which Environment to use
        
        Test Plan:
            Project Name:
            Retail Data Warehouse

            Testing Type:
            ETL Testing

            Environment:
            QA Database

            Resources:
            2ETL Testers

            Duration:
            10Days

Phase 3 : Test Design
    Now we create:
        Test Scenarios
        Test Cases 
        Validation Queries

        how will we test ?

        Amit  AMIT

        Requirement: No duplicate Customer IDS allowed
        Test Scenario: verify duplicate records are rejected

        Requirement: Age must be greater than 18
        Test Scenario: Verify records with age less than 18 are reject

Phase 4 - Test Execution
    Tester runs:
        ETL Jobs
        SQL Queries
        Validation Scripts    

    Compares:
        Source Data vs Target Data

        Requirement met ? YES
        Test Case Status: PASS

    
    Source: 2 records
    Target: 1 record

    Pass or Fail

Defect Reporting
    Salary + 10%

    11000
    10500

    what should tester do ?
    Raise defect.

        Defect ID: BUG0001
        ISSUE: Salary transformation incorrect
        Expected: 11000
        Actual: 10500
        
            