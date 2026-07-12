Yesterday we loaded data into PowerBI and Created visuals
But in real companies, data is never clean

You will get,
    missing values
    Wrong formats
    Duplicate rows
    Extra spaces
    Mixed date formats

Today we learn Power Query - the data cleaning engine inside Power BI

PowerBI is created by Microsoft, and Power Query is one of its most powerful features.

If you master Power Query, you can save hours of manual Excel Work.

Learning Objectives:
    Understand Power Query Editor
    Clean messy data
    Change data types
    Remove duplicates
    Split columns
    Replace values
    Load clean data to report

What is Power Query ?
    Power Query = Data Cleaning + Data Preparation Tool

    Works before dashboard creation
    Used in real companies daily
    No coding required (mostly gui based)

    Company exports data from ERP system
    Data goes to PowerBI
    First step Always = Cleaning using Power Query

messy_data.xlsx

    | Order_ID | Date       | City      | Product     | Sales_Amount |
    | -------- | ---------- | --------- | ----------- | ------------ |
    | 1        | 01-01-2024 | pune      | iPhone 14   | 80000        |
    | 2        | 02/01/24   | Mumbai    | Samsung S23 | 70000        |
    | 3        | Jan 3 2024 | BANGALORE | Dell Laptop | 65000        |
    | 4        | 05-01-2024 | Pune      | Earbuds     | NULL         |
    | 5        | 06-01-2024 | Delhi     | HP Laptop   | 60000        |
    | 6        | 06-01-2024 | Delhi     | HP Laptop   | 60000        |
    | 7        | 07-01-2024 | Mumbai    | iPhone 14   | 80000        |
    | 8        | 09-01-2024 | pune      | Earbuds     | 3000         |


Step 1 - Open Power Query Editor
    PowerBI -> Home -> Transform Data -> Power Query Opens

Step 2 - Fix City Names (Case Format)
    pune
    Pune
    BANGALORE

        Select City Column -> Transform -> Format -> Captitalize Each Word

Step 3 - Fix Date Format
    Select Date Column -> Data Type -> Date

    Power Query auto-converts mixed date formats

Step 4 - Handle Missing Values
    Sales_Amount -> Transform -> Replace NULL -> 0
    or
    Remove rows if business requires

Step 5 - Remove Duplicate Rows
    Home -> Remove Rows -> Remove Duplicates

Step 6 - Trim Extra Spaces
    Select Text Column -> Transform -> Format -> Trim

Step 7 - Close and Apply
    Loads Clean Data to PowerBI dashboard    

Dirty data = Wrong dashboard = Wrong business decision
Analysts spend 60–70% time cleaning data
Clean data = Trusted reports







Assignment 1 – Basic Cleaning

Fix:

✔ City case format
✔ Date column datatype


Assignment 2 – Intermediate

Do:

✔ Remove duplicate records
✔ Replace NULL Sales values

Assignment 3 – Advanced

Create new column:

Sales_Category:

Condition	Output
Sales > 70000	High
40000 – 70000	Medium
< 40000	Low

(Hint: Add Column → Conditional Column)




