ETL Testing Types

We learned:
    What is ETL ?
    ETL Architecture
    ETL Lifecycle
    Test Planning, Design, Execution

We will understand:
    Data Validation Testing
    Completeness Testing
    Transformation Testing
    Regression Testing


Every day:
    Orders Database
        ETL Process
            Data Warehouse
                Reports and Dashboard

    Management uses these reports to make business decisions

What happens if incorrect sales data reaches the dashboard ?
    Wrong reports
    Wrong business decisions
    Revenue loss
    Customer issues

This is why ETL testing is important

Type 1 : Data Validation Testing
    verfies whether the data loaded into the target matches the source.

    Source Data = Target Data

    Source Table
        CustomerID	    Name
        101	            Amit
        102	            Priya

    Target Table
        CustomerID	    Name
        101	            Amit
        102	            Priya


        Does source match target ?
        Data Validation Passed

    Source
        CustomerID	Name
        101	        Amit
        102	        Priya

    Target
        CustomerID	Name
        101	        Amit
        102	        Pooja

        Data Changed Priya becomes Pooja

    SQL Validation Example - Get all from source but it should be present in Target
        SELECT * 
        FROM Source_Customer
        EXCEPT
        SELECT * 
        FROM Target_Customer

        If records appear -> issue found


    Data Validation Checks
        Tester validate:
            Names
            Addresses
            Phone Numbers
            Salary
            Product Details
            Customer Information


Type 2 - Completeness Testing
    What is Completeness Testing
        Completeness Testing checks whether all records are loaded
        
        Can data be correct but incomplete ?    
        Yes


        Source Table - 5
            CustomerID
            101
            102
            103
            104
            105

        Target Table - 3
            CustomerID
            101
            102
            103

        is data accurate - yes
        is data complete - no

    Record Count Validation
        Source:
            SELECT COUNT(*)
            FROM Source_Customer;

        Result: 5

        Target:
            SELECT COUNT(*)
            FROM Target_Customer;

        Result: 5

        Completeness test : Pass

    

        Source:
            SELECT COUNT(*)
            FROM Source_Customer;

        Result: 50

        Target:
            SELECT COUNT(*)
            FROM Target_Customer;

        Result: 48

        What happened ? 2 records missing
        Completeness Test Failed


Type 3 - Transformation Testing
    What is Transformation Testing ?
        Verifies business rules applied during ETL
        This is one of the most important ETL testing activities

    Uppercase Conversion
        Customer Name -> UPPERCASE

        Source
            Name
            Amit

        Target
            Name
            AMIT

        Pass

        Transformation Worked

    Salary Increase
        Salary + 10%

        Source Salary:

            10000

        Expected Target:
            11000

        Pass

    Example:
        Banking:
            Interest Calculation

        Insurance:
            Premium Calculation

        Retail:
            Discount Calculation

        Telecom:
            Billing Calculation

        All require transformation testing.


    Validation Query
        Name must be uppercase
        Hint: UPPER(Customer_Name)
            Customer_Target
                Customer_Name
                AMIT
                Riya
        SELECT *
        FROM Customer_Target
        WHERE Customer_Name <> UPPER(Customer_Name)
                Riya   <> RIYA
        No Records


Regression Testing
    it ensures that existing functionality still works after changes

    Mobile banking app
    UP payment feature

    should we test only UPI ? No
    We must also test:
        Login
        Balance Checks
        Fund Transfer

    Because new changes can break old features

    Name -> Uppercase

    Add Email Validation

    Developer changes ETL Job

    Tester retest old functionality too

    Aimt -> AMIT

    After change
        Amit -> amit           

    New code broke old functionality

    Regression Testing catches this issue

