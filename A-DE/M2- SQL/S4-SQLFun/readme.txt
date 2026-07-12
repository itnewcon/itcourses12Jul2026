Session 4: SQL Fundamentals
    RDBMS concepts
    Tables, keys
    CRUD operations
    Constraints


Welcome,
    Till now we learned:
        Data Engineering Basics
        Data formats
        Linux & Git

Now we enter one of the most important skills.
    SQL (Structured Query Language)

    How do we store and query data in companies? databases and SQL

Part 1 - RDBS Concepts
    We are starting SQL Fundamentals, which is the backbone of DE, DA, 
    and backend development.

    Today we will learn how to store, manage and retrive that data using SQL

    What is RDBMS?
        RDBMS stands for Relational Database Management System
            Data is stored in tables (rows and columns)
            Just like Excel Sheet
            Tables are related to each other

        Example:
            ID	Name	Age
            1	Rahul	20
            2   Nishita 22
            3   Akhila  23

        Customer Table:
            customer_id	    name	city

        Orders Table:
            | order_id | customer_id | amount |

        “Each row = record / observations
        Each column = attribute / features ”    

    Tools/ Popular RDBMS:
        MySQL
        PostgreSQL
        SQL Server

Tables and Keys
    Tables stores data, but how do we uniquely identify a row ?
    keys control relationships.

    Types of Keys
        1. Primary Key:
            uniquely identifies each record
            can not be null
            can not be duplicate

            Example:
                CREATE TABLE students(
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50)
                );


                CREATE TABLE customers(
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(50)
                );

        2. Foreign key creates relationship between tables
                CREATE TABLE orders(
                    order_id INT PRIMARY KEY AUTO_INCREMENT,
                    customer_id  INT,
                    FOREIGN KEY (customer_id ) REFERENCES customers(id)
                )

            Note: One Customer and Many Order

            Why do we need relationships between tables ?
                    avoid duplication, connect data

            Can Primary key be duplicate ? No

Part 3 - CRUD operations - c- create, r- read, u - update, d-delete

        CRUD means: Create, Read, Update, Delete

        Create Table
            CREATE TABLE employees(
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(50),
                salary INT
            );
            We created structure only — no data yet.
        
        CREATE - INSERT Data
            INSERT INTO employees VALUES(1,'Rahul',30000);
            INSERT INTO employees VALUES(2,'Amit',40000);

        READ: SELECT (Read Data)
            SELECT * 
            FROM employees;

            Explain:
                * means all columns

        UPDATE: Modify Data
            UPDATE employees
            SET salary = 50000
            WHERE id = 1;

        DELETE: Remove data
            DELETE FROM employees
            WHERE id = 2;

        Which command is used to fetch data? SELECT


PART 4: Constraints
    Constraints are rules applied to table data.

    Types
        NOT NULL
            name VARCHAR(50) NOT NULL

            Cannot leave empty

        UNIQUE
            email VARCHAR(100) UNIQUE

            No duplicates allowed

        PRIMARY KEY
            Unique + Not Null

        FOREIGN KEY
            Relationship

        Example
            CREATE TABLE users(
                id INT PRIMARY KEY,
                email VARCHAR(100) UNIQUE,
                name VARCHAR(50) NOT NULL
            );

            CREATE TABLE orders(
                order_id INT PRIMARY KEY,
                amount INT CHECK (amount > 0)
            );

        Why constraints are important?   data accuracy, validation


HANDS-ON PRACTICE

    Task 1
        Create table:
            CREATE TABLE students(
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(50),
                age INT
            );

    Task 
        Insert 5 records
            INSERT INTO employees VALUES(1,'Rahul',14);

    Task 3
        Show all data
            SELECT * 
            FROM students;

    Task 4
        Update one record
            UPDATE students
            SET age = 15
            WHERE id = 1;

    Task 5
        Delete one record            
            DELETE FROM students
            WHERE id = 1;



Run using ⚡ Execute button.
    CREATE DATABASE company_db;

Now use database:
    USE company_db;

Create Students Table
    CREATE TABLE students(
        id INT PRIMARY KEY AUTO_INCREMENT,
        name VARCHAR(50),
        age INT
    );

On left side:
    Schemas → company_db → Tables
        students

Insert 5 Records    
    INSERT INTO students( name, age) 
    VALUES ('Rahul', 20),
    ('Amit',22),
    ('Sneha',23),
    ('Priya',21),
    ('Karan',23);

    Run Query

Read Data (SELECT)
    SELECT *
    FROM students;

Update Data
    UPDATE students
    SET age = 25
    WHERE id = 1

VERIFY ?
    SELECT *
    FROM students;

Delete Data
    DELETE FROM students
    WHERE id = 2;

    VERIFY ? 
        SELECT * 
        FROM students;

Interview Questions:
    Q1 What is RDBMS?
        Data stored in tables with relationships

    Q2 Difference between Primary Key and Unique?
        PK = unique + not null
        Unique = allows one NULL

    Q3 What is CRUD?
        Create, Read, Update, Delete

Summary:
    RDBMS basics
    Tables & keys      
    CRUD operations
    Constraints          