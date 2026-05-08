Excel Dashboards

Learning Objectives
    Understand what a dashboard is
    Create interactive Excel dashboard
    Use pivot tables and pivot charts
    present insights like a data analyst

you have cleaned data, analyzed it, and created charts
We combine everything into one powerful view - a dashboard.

dashboard answers questions at a glance

What is an excel dashboard ?
    A single screen summary
    Uses:
        Pivot Tables
        Charts
        Filters

    Helps in decision making

    Dashboards turn data into decisions

Dataset - Clean Expense Data
expense_data

| Date       | Category      | Amount | Payment Mode |
| ---------- | ------------- | ------ | ------------ |
| 01-01-2024 | Rent          | 12000  | Cash         |
| 03-01-2024 | Groceries     | 4500   | Cash         |
| 05-01-2024 | Electricity   | 1800   | Online       |
| 06-01-2024 | Internet      | 1200   | Online       |
| 08-01-2024 | Mobile Bill   | 800    | UPI          |
| 10-01-2024 | Transport     | 2500   | Cash         |
| 12-01-2024 | Entertainment | 3000   | Card         |
| 15-01-2024 | Medical       | 1500   | Cash         |
| 18-01-2024 | Dining Out    | 2200   | Card         |
| 20-01-2024 | Shopping      | 4000   | UPI          |


Step 1 - Create Pivto Table
    Select Dataset
    Insert Pivot Table
    Rows -> Category
    Values -> Sum of Amount

    Total spending per category

Step 2 - Create pivot charts

    Chart 1 : Column Chart
        Category vs Total Amount
        Title: Expense by Category

    Chart 2 : Pie Chart
        Category vs Amount
        Show % labels
        Title: Expense Distribution
    
    Chart 3 : Line Chart
        Date vs Amount
        Title: Expense Trend Over Time
    
Step 3 - Add Slicers
    Click Pivot Table
    Insert -> Slicer
    Choose:
        Category
        Payment Mode

        Slicers make dashboards interactive

    
Step 4 - KPI Section

    Total Expense  = Sum(Amount)
    Highest Expense = Max(Amount)
    Average Expense = Average(Amount)

    Format KPIs with:
        Bold
        Large font
        Border Boxes

Step 5  Dashboard Layout
    Keep all charts on one sheet
    Align neatly
    Remove gridlines
    Add Dashboard Title

Monthly Expense Analysis Dashboard

Project Objective
    Create an interactive Excel dashboard that shows:
        Spending pattern
        Top expense categories
        Monthly trends

    Project Tasks

        Create at least 3 Pivot Charts
        Add 2 Slicers
        Show 3 KPIs
        Answer analysis questions:
            Which category costs the most?
            Where can we save money?
            Which payment mode is used most?

| Date       | Category      | Sub Category     | Amount (₹) | Payment Mode |
| ---------- | ------------- | ---------------- | ---------- | ------------ |
| 01-01-2024 | Rent          | House Rent       | 12000      | Cash         |
| 02-01-2024 | Utilities     | Electricity      | 1800       | Online       |
| 03-01-2024 | Groceries     | Monthly Grocery  | 4500       | Cash         |
| 04-01-2024 | Utilities     | Internet         | 1200       | Online       |
| 05-01-2024 | Utilities     | Mobile Bill      | 800        | UPI          |
| 06-01-2024 | Transport     | Fuel             | 2500       | Cash         |
| 07-01-2024 | Entertainment | Movies           | 1200       | Card         |
| 08-01-2024 | Healthcare    | Medical          | 1500       | Cash         |
| 09-01-2024 | Food          | Dining Out       | 2200       | Card         |
| 10-01-2024 | Shopping      | Clothes          | 4000       | UPI          |
| 11-01-2024 | Entertainment | OTT Subscription | 1800       | Card         |
| 12-01-2024 | Groceries     | Vegetables       | 2000       | Cash         |
| 13-01-2024 | Transport     | Cab              | 1200       | UPI          |
| 14-01-2024 | Healthcare    | Pharmacy         | 900        | Cash         |
| 15-01-2024 | Food          | Snacks           | 700        | Cash         |
| 16-01-2024 | Shopping      | Accessories      | 1500       | Card         |
| 17-01-2024 | Utilities     | Gas              | 1100       | Online       |
| 18-01-2024 | Entertainment | Games            | 900        | UPI          |
| 19-01-2024 | Food          | Restaurant       | 2600       | Card         |
| 20-01-2024 | Savings       | Investment       | 5000       | Online       |

WHY THIS DATASET IS PERFECT FOR THE PROJECT
Pivot Tables
    Category → Total Amount
    Payment Mode → Total Spend
    Sub Category → Expense breakdown

Charts You Can Create
    Column Chart → Category vs Total Amount
    Pie Chart → Expense Distribution
    Line Chart → Date vs Amount
    Bar Chart → Top Spending Categories    

Slicers
    Category
    Payment Mode
    Date

KPIs You Can Show
    Total Expense
    Highest Expense Category
    Average Daily Spend
    Cash vs Online spending    

Which category has the highest expense?
Which sub-category consumes more money?
Which payment mode is used most?
Where can expenses be reduced?