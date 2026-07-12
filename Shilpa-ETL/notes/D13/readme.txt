ETL Test scenarios
Learning Goal
    Understand what an ETL Test Scenario is
    Differentiate Test Scenario vs Test Case
    Create ETL Test Scenarios from Requirements
    Complete ETL Test Coverage
    Real Project ETL Scenarios

First responsibilities of an ETL Tester
    Load Active employees from Source to Target

Before writing SQL queries, what should a tester do ?
    Execute ETL Job ?
    Create Test Scenarios
    Raise Defects


What is a Test Scenario ?
    High-Level Testing Condition

    What needs to be validate ?
    validate page title should be 'Google'

        test('validate page title should be Google', ({page})=>{
            page.goto('www.google.com');
            expect(page).toHaveTitle(/Google/);
        });

    Requirement: Only Active Customers should be loaded
    Scenario: Verify only Active customers are loaded into target


Test Scenario vs Test Case
    Test scenario
        High Level
            Verify Duplicate Records are Removed

    TestCase:
        Detailed Steps:
        Step 1: Count duplicates in source
        Step 2: Execute ETL
        Step 3: Check Target

        Executed:
            No duplicates should exist
    

Why do we create Test Scenarios ?
    Ensure Requirement Coverage
    Avoid missing tests
    Better Planning
    Easier Traceability
    Better Test Case Creation

ETL Scenario Creation Process
    BRD
    SRS
    MD
    BR
    Test Scenarios
    Test Cases


requirement
    Load employee data daily
    only active employees
    salary > 0
    department mandatory
    duplicate employees not allowed

How many scenarios can you Identify ?

Common ETL Scenario Categories ?
    Data Validation
    Completeness Validation
    Transformation Validation
    Duplicate Validation
    NULL Validation
    Data Type Validation e.g. age should be number
    Performance Validation
    Error Handling Validation


S1 - Verify source data is extracted successfully
S2 - Verify all source records are loaded into target
S3 - Verify source and target records counts match
S4 - Verify source-to-target column mapping
S5 - Verify data type conversion is correct
     Varchar -> Date

S6 - Verify Business transformation rules are applied
     Name -> UPPER(Name)

S7 - Verify duplicate records are removed
S8 - Verify NULL values are handled correctly
S9 - Verify mandatory fields are populated
S10 - Verify rejected records are logged
S11 - Verify incremental load functionality
S12 - Verify full load functionality
S13 - Verify referential integrity between parent and child tables
S14 - Verify default values are assigned correctly
S15 - Verify date format transformations
      DD/MM/YYYY -> YYYY-MM-DD

S16 - Verify data truncation does not occur
S17 - Verify target constraints are maintained
S18 - Verify ETL job execution completes successfully
S19 - Verify ETL performance meets SLA requirements
S20 - Verify error records are redirected to reject tables


Hands-On Exercise
    Requirement
        Customer Data Load
        Business Rules:
            1. Only Active Customers
            2. Email must be Unique
            3. Customer ID cannot be NULL
            4. Duplicate customers should be removed
            5. Load data daily

        Create Test Scenarios

    S1 - Verify only Active Customers are loaded
    S2- Verify email of customer is unique
	S3-Verify Customer Id is not NULL
	S4-Verify that duplicate customer recirds are removed
	S5-Verify that the data is loaded daily



Banking Example:
    Load Account Transactions
    Negative amounts not allowed
    Transaction Data mandatory
    Duplicates not allowed

Scenarios



source validation ?
target validation ?
mapping validation ?
transformation validation ?
data Quality validation ?
error handling covered ?
performance ?

Requirement:

Employee Data Load

Only Active Employees.

Salary > 0.

Department Mandatory.

Email Unique.

Create 5 Test Scenarios.