A company stores daily sales transactions in MSQL Server database

    The business wants to:
        1. Extract sales data from SQL Server using ADF
        2. Process and clean the data using Azure Databricks
        3. Calculate business metrics such as:
            Total Sales
            Total Orders
            Revenue by City
            Revenue by Product

        4. Store the transformed data in a reporting layer (Data Lake or SQL table)
        5. Schedule the pipeline to run automatically every day at midnight
        6. Monitor pipeline execution and log failures


Company has SQL Server Database
    Database
        SalesDB

    Table
        Sales

    Sample data:

    Output:
        City    TotalRevenue
        Pune    100000
        Mumbai  1000    

    SQL Server

    ADF

    Azure Data Lake

    Azure DB

    Azure Data Lake

    Reporting



Step 1: Create SQL Server Database

If using local SQL Server:

Create database:

CREATE DATABASE SalesDB;
GO

Create table:

CREATE TABLE Sales
(
    OrderID INT,
    CustomerName VARCHAR(100),
    Product VARCHAR(100),
    Quantity INT,
    Price DECIMAL(10,2),
    City VARCHAR(100)
);

Insert data:

INSERT INTO Sales VALUES
(1,'Amit','Laptop',1,50000,'Pune'),
(2,'Rahul','Mouse',2,500,'Mumbai'),
(3,'Sneha','Laptop',1,50000,'Pune');


Step 2: Create Azure Data Lake

Create Storage Account with:

Hierarchical Namespace = Enabled

Create containers:

raw
processed

Step 3: Create Azure Data Factory

    Create:

    ADF_Sales_Project

    Launch Studio.

Step 4: Connect SQL Server to ADF

    Create Linked Service.

    Manage
    Linked Services
    → New
    → SQL Server

    Fill:

    Server Name
    Database Name
    Username
    Password

    Test Connection.



Yes, for learning **ADF + SQL + Databricks**, using **Azure SQL Database** is usually much easier than using localhost SQL Server.

### Why Azure SQL Database is easier?

✔ No Self-hosted Integration Runtime
✔ No Windows Authentication issues
✔ No firewall issues on your laptop
✔ Direct connection from ADF
✔ Similar to many cloud-based production environments

---

# 🎯 Project Goal

Build this complete flow:

```text id="y5w6yo"
Azure SQL Database
        ↓
Azure Data Factory
        ↓
Azure Data Lake
        ↓
Azure Databricks
        ↓
Processed Output


PHASE 1 — CREATE AZURE SQL DATABASE

Step 1: Open Azure Portal

    Go to:

    [Microsoft Azure Portal](https://portal.azure.com?utm_source=chatgpt.com)

    Login.

Step 2: Create Resource Group

    Search:

    Resource Groups

    Click:

    Create

    Fill:

    | Field          | Value                      |
    | -------------- | -------------------------- |
    | Resource Group | rg-adf-project             |
    | Region         | Central India (or nearest) |

    Click:

    Review + Create

Step 3: Create Azure SQL Database
    Search:
    SQL Databases


    Click:

    Create



    Database Details

    | Field          | Value          |
    | -------------- | -------------- |
    | Resource Group | rg-adf-project |
    | Database Name  | SalesDB        |



Step 4: Create New SQL Server

Click:

Create New


Fill:

| Field       | Example            |
| ----------- | ------------------ |
| Server Name | sales-server-12345 |
| Location    | Same Region        |
| Admin Login | sqladmin           |
| Password    | Strong password    |

Example:

sqladmin

Password:

Password@12345

(Use your own strong password.)


Click OK.


Step 5: Cost Setting

For learning:

Click:

Configure Database

Choose the smallest/cheapest option available in your subscription.



Create database.

Wait for deployment.


PHASE 2 — ALLOW ACCESS

## Step 6: Open SQL Server Resource

After deployment:

Open:

sales-server-12345



Step 7: Configure Firewall

Go to:

Networking

Enable:

Allow Azure Services

Add your current public IP.

Save.


PHASE 3 — CREATE TABLE

## Step 8: Open Query Editor

Open:

SalesDB

Select:

Query Editor

Login using:

sqladmin

and your password.


Step 9: Create Table

Execute:

CREATE TABLE Sales
(
    OrderID INT,
    CustomerName VARCHAR(100),
    Product VARCHAR(100),
    Quantity INT,
    Price DECIMAL(10,2),
    City VARCHAR(100)
);


## Step 10: Insert Data

Execute:

INSERT INTO Sales VALUES
(1,'Amit','Laptop',1,50000,'Pune'),
(2,'Rahul','Mouse',2,500,'Mumbai'),
(3,'Sneha','Laptop',1,50000,'Pune');


Step 11: Verify Data

Execute:

SELECT * FROM Sales;


You should see 3 rows.


PHASE 4 — CREATE DATA LAKE

## Step 12: Create Storage Account

Search:

Storage Accounts


Create new.


Important

Enable:

Hierarchical Namespace


Create storage account.

Step 13: Create Containers

Create:

raw

and
processed




PHASE 5 — CREATE DATA FACTORY

## Step 14: Create ADF

Search:

Data Factory


Create:
ADF-SalesProject


Launch Studio.

PHASE 6 — CONNECT SQL DATABASE

## Step 15: Create Linked Service

Go:
Manage
→ Linked Services
→ New

Select:
Azure SQL Database



Step 16: Fill Connection

Server:
sales-server-12345.database.windows.net

Database:

SalesDB

Username:

sqladmin

Password:

Your password.

Test Connection.

Create.
PHASE 7 — COPY SQL TO DATA LAKE

## Step 17: Create SQL Dataset

Dataset:
DS_SQL_Sales

Table:
Sales


Step 18: Create Data Lake Dataset

Dataset:
DS_RawSales

File:
sales.csv

Container:
raw


Step 19: Create Pipeline

Pipeline:

Copy_SQL_To_DataLake


Step 20: Add Copy Activity
Source:
DS_SQL_Sales


Sink:

DS_RawSales


Step 21: Run Pipeline

Debug.

Verify:
    raw/sales.csv


exists.



PHASE 8 — DATABRICKS INTEGRATION

After SQL → Data Lake works successfully, the next stage is:

ADF
 ↓
Databricks Notebook
 ↓
Transform Sales Data
 ↓
processed container


That is the Databricks portion of the project.

