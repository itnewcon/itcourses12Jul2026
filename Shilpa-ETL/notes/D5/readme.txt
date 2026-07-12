SQL Joins for ETL Testing

SQL Joins   
    Can all project data exist inside one table?

    Real projects have multiple tables.
        Example:
            Customer Table
            Order Table
            Product Table
            Department Table
            Employee Table

    To combine information from multiple tables, we use Joins.


Today we learn:
    Inner Join
    Left Join
    Right Join
    Full Join

how ETL testers validate relationships between source and target tables

Suppose you work in an HR Company

You have 2 tables
    Employee Table
        EmpID	Name	DeptID
        101	    Amit	1
        102	    Priya	2
        103	    Rahul	1
        104	    Sneha	3
        105	    Rohan	NULL


    Department Table
        DeptID	Department
        1	    IT
        2	    HR
        3	    Sales
        4	    Finance

    How do we know Amit belongs to IT?
    We join tables

    Create Employee Table
    Insert data

    Create Department Table
    Insert data


Why ETL Testers Use Joins
    ETL testers frequently validate:
        Source Tables
            transformation
                target tables

    Did all customers load correctly ?
    is department mapping correct ?
    did foreign keys map correctly ?
    are orphan records present ?

    Joins help answer these.

Shilpa you are registered with amazon
not a singe purchasing you did.

1. Inner Join
    Returns only matching records from both tables

    employee ∩ department


    SELECT E.EmpId, E.Name, D.Department
    FROM Employee E
    INNER JOIN DEPARTMENT D
    ON E.DeptID = D.DeptID


    Output
    EmpID	Name	Department
    101	    Amit	IT
    102	    Priya	HR
    103	    Rahul	IT
    104	    Sneha	Sales

    Notice:

    Rohan missing.    Why?
    Because NULL has no matching department.


Employee has DeptID = 10
Department table has no DeptID 10.
Will INNER JOIN show it?


ETL Testing Example
    Tester validates:
        Employee records loaded only when valid departments exist.

    SELECT *
    FROM Employee_Source E
    INNER JOIN Department_Source D
    ON E.DeptID=D.DeptID;


2. LEFT JOIN
    What is Left Join?
    Returns:
        All records from LEFT table + matching records from RIGHT table.

    Rahul  NULL
    All Employees
        + Matching Departments

    SELECT E.Name,  D.Department
    FROM Employee E
    LEFT JOIN Department D
    ON E.DeptID=D.DeptID;


    Output
    Name	Department
    Amit	IT
    Priya	HR
    Rahul	IT
    Sneha	Sales
    Rohan	NULL

    Why use LEFT JOIN?
            To identify unmatched records.

ETL Example
    Requirement:
    Verify all source employees loaded.

    Tester query:

        SELECT *
        FROM Employee_Source S
        LEFT JOIN Employee_Target T
        ON S.EmpID=T.EmpID
        WHERE T.EmpID IS NULL;

    Purpose:
    Find missing records.

3. RIGHT JOIN
    What is Right Join?
    Returns:
    All records from RIGHT table + matching LEFT records.



    Output
        Name	Department
        Amit	IT
        Rahul	IT
        Priya	HR
        Sneha	Sales
        NULL	Finance

        Finance appears.
        No employees assigned.

        Why is Finance showing NULL employee? No employee belongs to Finance

        ETL Example
            Tester validates:
            Did all departments get loaded?

4. FULL JOIN
    What is Full Join?
        Returns:
        Everything from both tables.        

    Output
        Name	Department
        Amit	IT
        Priya	HR
        Rahul	IT
        Sneha	Sales
        Rohan	NULL
        NULL	Finance

        All records appear.    

     When would FULL JOIN help ETL testers?  
     Finding unmatched records from both systems. 





Hands-On Activities
    Task 1
    Show employee names with departments.

        SELECT E.Name,
            D.Department
        FROM Employee E
        INNER JOIN Department D
        ON E.DeptID=D.DeptID;

    Task 2
    Find employees without departments.

        SELECT *
        FROM Employee E
        LEFT JOIN Department D
        ON E.DeptID=D.DeptID
        WHERE D.DeptID IS NULL;

    Task 3
    Find departments without employees.
        SELECT *
        FROM Employee E
        RIGHT JOIN Department D
        ON E.DeptID=D.DeptID
        WHERE E.EmpID IS NULL;

    Task 4
    Display everything.
        SELECT *
        FROM Employee E
        FULL JOIN Department D
        ON E.DeptID=D.DeptID;



Session Summary
    Today we learned:
        Inner Join
        Left Join
        Right Join
        Full Join
        Matching records
        Missing records detection
        Source-to-target validation
        Relationship testing


Case 1: Records in LEFT table but NOT in RIGHT table
    Question:
    Which employees do not have matching departments?

    Use:
        SELECT *
        FROM Employee E
        LEFT JOIN Department D
        ON E.DeptID = D.DeptID
        WHERE D.DeptID IS NULL;

Case 2: Records in RIGHT table but NOT in LEFT table

    Question:
    Which departments have no employees?

    Use:
    SELECT *
    FROM Employee E
    RIGHT JOIN Department D
    ON E.DeptID = D.DeptID
    WHERE E.EmpID IS NULL;


Case 3: Unmatched Records from BOTH Tables
    Question:
    Show everything that does NOT match

    Use:
        SELECT *
        FROM Employee E
        FULL JOIN Department D
        ON E.DeptID = D.DeptID
        WHERE E.DeptID IS NULL
        OR D.DeptID IS NULL;