Cursor and Procedural SQL
    Till now we learned:
        SQL basics
        Joins, subqueries, window functions

    But today we move into : Procedural SQL (logic + control + automation )

    SQL normally works on entire tables, but what if we want to process 
    row-by-row
    like a loop in programming.
        1  amit   maths   90     
        2  rahul  science 80

    That’s where Cursor and Procedural SQL come into the picture.

Part 1: What is Procedural SQL ?
    Procedural SQL means:
        SQL + programming logic

    We can write:
        If conditions
        Loops
        Variables
        Procedures

        Just like coding in languages like Python or Java

    Why do we need logic in SQL ?
        automation, complex processing.


Suppose you are a teacher
    You have 100 students

    Normal SQL says:
        Give me all failed students at once

    But procedural SQL says:
        Take one student at a time and process individually

        That row-by-row processing is called: Cursor

Part 1 - What is Procedural SQL
    Procedural SQL means
    SQL + Programming Logic

    We can write:
        Variables
        conditions
        Procedures
        Loops
        Error Handling
        Automation scripts

    Why do we need procedural SQL ?
        Can normal SQL do everything ? No

        Sometimes business need:
            automation
            validations
            row-by-row processing
            scheduled jobs
            ETL pipelines
            report generation

        That's where procedural SQL helps

    Examples:
        Banking: calculate interest account-by-account
        E-Commerce: Process orders one by one
        Payroll: Generate salary slips employee-wise
        ETL Systems: Validate rows before loading

Part 2 - Variables
    What is Variable ?
        variable stores temporary data
        
        Python:
            name="John"

        SSMS - SQL Equivalent
            DECLARE @name VARCHAR(50);      Create Bank Account
            SET @name = 'John';             Deposit money 
            PRINT @name;                    Withdraw
            
        MySQL Workbench:
            SET @name = "John";
            SELECT @name;
            SELECT CONCAT("Hello ",@name);


            SET @city = "Pune";
            SET @salary="1500000";
            SELECT @city, @salary;

Practice Tasks
    Task 1
        Create variable:
        @course

        Store:
            SQL Training
            Print it.

        Solution
            SET @course = 'SQL Training';
            SELECT @course;

    Task 2
        Create:
            @student
            @marks

        Print both together.


Part 3 - If else conditions
    Now let's add decision making

    Python:
        if amount > 500:
            print("High Order")
        else:
            print("Low Order")

    
    SSMS - SQL Version:
        DECLARE @amount INT = 700;

        IF @amount > 500
            PRINT 'High Order';
        ELSE
            PRINT 'Low Order';

        
        Example:
            DECLARE @marks INT = 35;

            IF @marks > 40
                PRINT 'PASS';
            ELSE
                PRINT 'FAIL';

            

    MySQL Workbench

        Inside Procedure will work 
            SET @amount = 700

            IF @amount > 500 THEN
                SELECT 'High Order';
            ELSE
                SELECT 'Low Order';
            END IF;


        Example: IF Statement Inside a Stored Procedure
            DELIMITER //

            CREATE PROCEDURE CheckOrder()
            BEGIN
                DECLARE amount INT DEFAULT 700;

                IF amount > 500 THEN
                    SELECT 'High Order' AS OrderCategory;
                ELSE
                    SELECT 'Low Order' AS OrderCategory;
                END IF;
            END //

            DELIMITER ;

            Execute it:
                CALL CheckOrder();

            Output:
                High Order

        Example 2:
            DELIMITER //
            CREATE PROCEDURE Checkmarks()
            BEGIN
                DECLARE marks INT DEFAULT 95;
                If marks >80 THEN
                SELECT 'pass' as markscategory;
                ELSE
                SELECT 'fail' as markscategory;
                END IF;
            END //

            call Checkmarks();

    IF NOT IN PROCEDURE THEN
        
        SET @amount = 700;

        SELECT IF(@amount > 500,
                'High Order',
                'Low Order') AS OrderCategory;








What is Cursor
    Now comes the most important topic:
    Cursor is used when we want to process data One Row At A Time


Cursor and Procedural SQL
    Till now we learned:
        SQL basics
        Joins, subqueries, window functions

    But today we move into : Procedural SQL (logic + control + automation )

    SQL normally works on entire tables, 
    but what if we want to process row-by-row
    like a loop in programming.

    That’s where Cursor and Procedural SQL come into the picture.

Part 1: What is Procedural SQL ?
    Procedural SQL means:
        SQL + programming logic

    We can write:
        If conditions
        Loops
        Variables
        Procedures

        Just like coding in languages like Python or Java

    Why do we need logic in SQL ?
    automation, complex processing.

PART 2: CURSOR (Row-by-Row Processing)
    Cursor is used when we want to process data: One row at a time
        
    Imagine:
        You have 100 students
        Instead of checking all at once
        You check one student at a time

    You check:
        First student
        Second student
        Third student

        One-by-one
        That is exactly what Cursor does

    That is Cursor.
    
    Important Note
        Cursor is slow
        Memory Consuming
        Used in legacy systems
        Avoid in big data (use set-based queries instead)

        Modern systems prefer:
            Set-Based Queries
            instead of row-by-row processing.

    Example: This cursor will fetch: All name values from students table.
    Suppose Table: students

        contains:
            1   amit    maths   90
            2   rahul   science 80

        We want to print every student name one-by-one        

        Cursor Syntax:

        Step 1 - DECLARE Cursor - meaing prepare cursor using query
            cursor knows now : i need all names from students table

        CODE:
            DECLARE student_cursor CURSOR FOR
            SELECT name FROM students;

        Step 2 - Open Cursor- activating cursor
                 Opening a book
            // activates the cursor
            OPEN student_cursor;

        Step 3 - FETCH Row - take first row and store into variable
            // Get the first row
            FETCH NEXT FROM student_cursor INTO @name;

        Step 4 - WHILE Loop - @@FETCH_STATUS ? whether fetch was successful
            // last fetch was successful - 0 meaning successful & -1 no rows left
            WHILE @@FETCH_STATUS = 0
            BEGIN
                PRINT @name    // display the current student name

                FETCH NEXT FROM student_cursor INTO @name;
            END;

        CLOSE student_cursor;
        DEALLOCATE student_cursor;  // completely remove cursor from memory

    Flow:
        Create cursor
        Open it
        Fetch first row
        Loop until no rows left
        Print each name
        Close and delete cursor        

    Cursor = Reading a book line by line
        DECLARE → Pick the book
        OPEN → Open the book
        FETCH → Read a line
        WHILE → Continue reading
        CLOSE → Close book
        DEALLOCATE → Put book back    


    Step-by-Step
        Step	Meaning
        DECLARE	Define cursor
        OPEN	Start cursor
        FETCH	Get row
        LOOP	Process
        CLOSE	End cursor

    Why cursor is not preferred in modern systems?”
    (slow, not scalable)

Where Cursor is Still Used?
    Legacy ERP systems
    Old banking applications
    Complex validation workflows
    Row-level auditing


PART 3: STORED PROCEDURES
    A Stored Procedure is:
        A reusable SQL program stored in database

    Example
        Instead of writing query again and again, we store it once and reuse.

    Example
        CREATE PROCEDURE GetAllOrders
        AS
        BEGIN
            SELECT * FROM orders;
        END;


    Execute Procedure
        EXEC GetAllOrders;

    Benefits
        Reusable
        Faster
        Secure
        Easy to maintain

    Where can we use stored procedures?”
        reports, APIs, ETL


PART 4: LOOPS & CONDITIONAL LOGIC
    Now let’s add programming logic inside SQL

    IF Condition
        IF @amount > 500
            PRINT 'High Order';
        ELSE
            PRINT 'Low Order';
    
    WHILE Loop
        DECLARE @i INT = 1;

        WHILE @i <= 5
        BEGIN
            PRINT @i;
            SET @i = @i + 1;
        END;


    MySQL Workbench:
        1. Without Procedure doesn't work:
            SET @i = 1;

            WHILE @i <= 5 DO
                SELECT @i;
                SET @i = @i + 1;
            END WHILE;

        2. With Procdedure
            DELIMITER //
            CREATE PROCEDURE print_numbers()
            BEGIN

                DECLARE i INT DEFAULT 1;

                WHILE i <= 5 DO

                    SELECT i;

                    SET i = i + 1;

                END WHILE;

            END //

            DELIMITER ;
            
            # Run the procedure
            CALL print_numbers();

    Works like loops in programming
        Used for automation

    Where can loops be useful in database?”
        batch processing, ETL

Hands-On - MySQL Workbench
    create database trainingdb;

    use trainingdb;

    CREATE TABLE orders
    (
        order_id INT PRIMARY KEY,
        customer_name VARCHAR(100),
        amount DECIMAL(10,2),
        order_date DATE
    );

    SHOW TABLES;

    INSERT INTO orders
    VALUES
    (1,'Amit',250,'2026-06-01'),
    (2,'Rahul',800,'2026-06-01'),
    (3,'Priya',1200,'2026-06-02'),
    (4,'Neha',350,'2026-06-02'),
    (5,'John',950,'2026-06-03'),
    (6,'Karan',150,'2026-06-03'),
    (7,'Sneha',700,'2026-06-04');


    SELECT * FROM orders;


    DELIMITER $$
    CREATE PROCEDURE GetHighOrders()
    BEGIN
            SELECT *
            FROM orders
            WHERE amount > 500;

    END $$
    DELIMITER ;


    SHOW PROCEDURE STATUS
    WHERE Db='trainingdb';

    CALL GetHighOrders();



Parameterized - Tested on MySQL Workbench
    IN        → Input parameter
    p_amount  → Variable name
    DECIMAL   → Data type

    DELIMITER $$
    CREATE PROCEDURE GetHighOrdersPara(
        IN p_amount DECIMAL(10,2)
    )
    BEGIN
            SELECT *
            FROM orders
            WHERE amount > p_amount;

    END $$
    DELIMITER ;

    CALL GetHighOrdersPara(800);


Multiple Parameters
    DELIMITER $$

    CREATE PROCEDURE GetOrdersRange
    (
        IN p_min_amount DECIMAL(10,2),
        IN p_max_amount DECIMAL(10,2)
    )
    BEGIN

        SELECT *
        FROM orders
        WHERE amount BETWEEN p_min_amount
                        AND p_max_amount;

    END $$

    DELIMITER ;

    Execute:
        CALL GetOrdersRange(300,1000);










Task 1- Stored Procdedure
    CREATE PROCEDURE GetHighOrders
    AS
    BEGIN
        SELECT * FROM orders WHERE amount > 500;
    END;



    RUN: EXEC GetHighOrders


Final Summary
    Today we learned:
        Topic	            Purpose
        Variables	        Store temporary data
        IF ELSE	            Decision making
        Cursor	            Row-by-row processing
        Loops	            Repetition
        Stored Procedures	Reusable SQL programs
        Procedural SQL	    SQL + Programming