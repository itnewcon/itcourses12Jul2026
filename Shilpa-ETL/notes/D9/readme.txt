Set operators
    Use set operations to compare source and target data and identify mismatches, missing
    records, duplicates issues.

Set Operators    
    Question ?

    Suppose source contains:

    EmpID
        101
        102
        103
        104

    Target
        EmpID
        101
        102
        104

    How do we quickly find missing records.

What are set operators ?
    Set operators combine results from multiple SELECT statements
    Think:
        Query 1 Result +
        Query 2 Result =
        Final Result


    Union
    Union All
    Intersect
    Minus

Hands-On 
    Create Source Table
        Employee_Source
            EmpID
            Name

        101, Amit
        102,Priya
        103, Rahul
        104, Sneha

    
    Create Target Table
        Employee_Target
            EmpID
            Name

        101, Amit
        102,Priya
        104, Sneha
        105, Karan

    Verify: Select Employee_Source
    Verify: Select Employee_Target

1. Union
    UNION combines results and removes duplicates

    select column
    from table1

    UNION

    select column
    FROM table2    


    Notice: Duplicate records removed

    ETL Usage:
        Used to create a combined unique list of records.


ETL Validation
    Validate all source records loaded into target

    SELECT *
    FROM Source_Table

    EXCEPT

    SELECT *
    FROM Target_Table

    Result: no rows returned

    Meaning: All records loaded PASS

Hands-On Activities
Task 1

Show all unique employee IDs.


Show all unique employee IDs from Source and Target.
Show all employee IDs including duplicates.
Find common employee IDs.
Find employee IDs present in Source but missing in Target.
Find employee IDs present in Target but missing in Source.

Find complete records present in Source but not in Target.
Find complete records present in Target but not in Source.

Count records in Source.
Count records in Target.

ETL Validation Scenario
    Requirement:
        Business says:
            All Source records must exist in Target.

        Validate it.


Display all records from both tables without duplicates.
Display all records including duplicates.
Find records exactly matching in both tables.

ETL Tester Scenario
    Requirement:
        Find missing records and extra records.

How can you determine whether Source and Target contain exactly the same data?

These are among the most frequently used SQL validation queries in real ETL Testing 
projects.













Find Highest Scoring Student in Each Class
        Problem Statement
            School wants: Rank students within their classes.

        Create Table
            CREATE TABLE students (
                student_id INT PRIMARY KEY,
                student_name VARCHAR(50),
                class_name VARCHAR(20),
                marks INT
            );
        Insert Data
            INSERT INTO students VALUES
            (1,'Riya','Class A',88),
            (2,'Arjun','Class A',95),
            (3,'Meera','Class A',75),
            (4,'Vikram','Class B',92),
            (5,'Pooja','Class B',85),
            (6,'Aman','Class B',80);
        Query
            SELECT
                student_name,
                class_name,
                marks,
                RANK() OVER (
                    PARTITION BY class_name
                    ORDER BY marks DESC
                ) AS class_rank
            FROM students;

        Output
            student_name	class_name	marks	class_rank
            Arjun	        Class A	    95	    1
            Riya	        Class A	    88	    2
            Meera	        Class A	    75	    3
            Vikram	        Class B	    92	    1
            Pooja	        Class B	    85	    2
            Aman	        Class B	    80	    3
