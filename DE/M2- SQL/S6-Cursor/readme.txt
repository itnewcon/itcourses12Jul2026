Cursor and Procedural SQL
    Till now we learned:
        SQL basics
        Joins, subqueries, window functions

    But today we move into : Procedural SQL (logic + control + automation )

    SQL normally works on entire tables, but what if we want to process row-by-row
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

Cursor and Procedural SQL
    Till now we learned:
        SQL basics
        Joins, subqueries, window functions

    But today we move into : Procedural SQL (logic + control + automation )

    SQL normally works on entire tables, but what if we want to process row-by-row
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

    That is Cursor.
    
    Important Note
        Cursor is slow
        Used in legacy systems
        Avoid in big data (use set-based queries instead)


    Example: This cursor will fetch: All name values from students table.

        DECLARE student_cursor CURSOR FOR
        SELECT name FROM students;

        // activates the cursor
        OPEN student_cursor;

        // Get the first row
        FETCH NEXT FROM student_cursor INTO @name;

        // last fetch was successful - 0 meaning successful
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

        Execute:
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

    Works like loops in programming
        Used for automation

    Where can loops be useful in database?”
        batch processing, ETL

Hands-On

Task 1- Stored Procdedure
    CREATE PROCEDURE GetHighOrders
    AS
    BEGIN
        SELECT * FROM orders WHERE amount > 500;
    END;
