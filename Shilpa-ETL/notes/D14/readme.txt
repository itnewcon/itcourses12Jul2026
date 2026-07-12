ETL Test Cases
    +ve
    -ve
    neutral

Learning Goal
    Understand ETL Test Cases
    Differentiate Test Scenario vs Test Case
    +ve and -ve Test Case


Requirement
    Test Scenario

Today we learn,
    Requirement
        T S
            T C

Requirement:
    Only Active Employees should be loaded

    Scenario:
        Verify Active Employees are loaded

    How do we actually test it ?
    Using Test Cases

What is a Test Case ?
    TC is a detailed document that describes:
        What to test
        How to test
        Expected result
        Actual result

Test Scenario vs Test Case
    Test Scenario
        Verify Active Employees are loaded

    Test Case
        Detailed
            Step 1:
            Query source table

            Step 2:
            Count active Employees
        
            Step 3:
            Run ETL Job

            Step 4:
            Query target table

            Expected:
            Counts should match

   

    Test Case 
    Test Case ID    
    Requirement - needs to be tested
    Scenario - name
    Test Steps - execute
    Expected - 
    Actual Result - 
    Status - Pass / Fail


Positive TC
    Verifies:
        Valid Data
        +
        Valid Business Rules
        =
        Successful Load

    Source
    101   Amit   A
    102   Priya  A

    Target
    101  Amit
    102  Priya


    +ve TC1
        Test Case ID
            TC_ETL_001

        Scenario: Verify Active Employee are loaded
        Steps:
            1. Query Source Table   
                SELECT *
                FROM Employee_Source
                WHERE Status='A';

            2. Run ETL Job   [ input/  logic  output/ ]

            3. Query Target Table
            SELECT *
            FROM Employee_Target;

        Result: All Active Employees should be loaded


        Test Case ID
            ?

        Scenario: VErify source and target counts match
        Steps:
            Source

            Target

        Expected Result:
            counts should match


 Positive Test Case 3
    Test Case ID
        TC_ETL_003

    Test Case Name
        Verify Employee Names are Loaded Correctly from Source to Target
    
    Requirement
        Employee names should be loaded accurately from Source to Target.
    
    Test Scenario
        Verify employee names are loaded correctly.
    
    Preconditions
        1. Source table contains employee data.
        2. ETL job has executed successfully.
        3. Target table is populated.
    
    Source Data
        Employee_Source
        EmpID	Name
        101	Amit
        102	Priya
        103	Rahul
    
    Test Steps
        Step 1
            Check source data.
                SELECT EmpID, Name
                FROM Employee_Source;

        Step 2
            Run ETL Job.
            Execute Employee ETL Load
        Step 3
            Check target data.
                SELECT Employee_ID, Employee_Name
                FROM Employee_Target;

        Step 4
            Compare Source and Target names.
                SELECT
                s.EmpID,
                s.Name AS Source_Name,
                t.Employee_Name AS Target_Name
                FROM Employee_Source s
                INNER JOIN Employee_Target t
                ON s.EmpID = t.Employee_ID;

        Expected Result
            EmpID	Source Name	Target Name
            101	Amit	Amit
            102	Priya	Priya
            103	Rahul	Rahul

    All names should match exactly.

    Validation Query (Most Common Interview Query)
        Find Name Mismatches
            SELECT
            s.EmpID,
            s.Name AS Source_Name,
            t.Employee_Name AS Target_Name
            FROM Employee_Source s
            INNER JOIN Employee_Target t
            ON s.EmpID = t.Employee_ID
            WHERE s.Name <> t.Employee_Name;

        Expected Output
            No Rows Returned

        Meaning: Test Passed








Negative Test Cases

