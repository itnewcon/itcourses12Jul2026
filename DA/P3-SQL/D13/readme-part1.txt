SQL Case Study

Till now we learned SQL queries individually
But in real companies, nobody asks: "Write SUM query"
They ask business question like:
    Why are sales decreasing?
    Which product is most profitable?
    Which city gives highest revenue?
    Which customers should we target?

Today we will solve a complete business case using SQL.

Learning Objectives.
    Analyze real business datasets
    Combine JOIN + GROUP BY + Aggregations
    Answer management-level questions
    Think like Data Analysts
    Write optimized SQL queries

Business Scenario
    Company: Online Electronics Store
    Company sells:
        Mobiles
        Laptops
        Accessories
    
    Management wants Monthly Performance Report

Dataset Tables

Customer Table

Customers Table
    customer_id	name	city
    1	        Amit	Pune
    2	        Sneha	Mumbai
    3	        Rahul	Bangalore
    4	        Pooja	Pune
    5	        Arjun	Delhi

Products Table
    product_id	product_name	category	price
    101	        iPhone 14	    Mobile	    80000
    102	        Samsung S23	    Mobile	    70000
    103	        Dell Laptop	    Laptop	    65000
    104	        HP Laptop	    Laptop	    60000
    105	        Earbuds	        Accessories	3000   


Orders Table
order_id	customer_id	product_id	quantity	order_date
1	        1	        101	        1	        2024-01-01
2	        2	        102	        1	        2024-01-02
3	        3	        103	        1	        2024-01-03
4	        1	        105	        2	        2024-01-05
5	        4	        104	        1	        2024-01-06
6	        5	        101	        1	        2024-01-07
7	        2	        105	        3	        2024-01-09

Business Questions + SQL Solutions

Q1. Total Company Revenue

Q2. Revenue by Category

Q3. Top Spending Customers

Q4. City Wise Revenue

Q5. Most Sold Product



Management Insights
    If Mobile revenue is highest → Increase mobile marketing
    If Pune has highest customers → Target Pune ads
    If Accessories selling high → Bundle with main products

