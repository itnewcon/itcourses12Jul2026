PowerBI + Dataset

Till now, we analyzed data using Excel and SQL
But in real companies, managers don't read Excel sheets or SQL tables.
they want dashboards - visual, interactive, real-time insights.

Today, we start learning PowerBI, one of the most popular Data Analytics tools used in companies
worldwide.

Power BI is developed by Microsoft and is widely used for:
    Business dashboards
    Sales reports
    KPI tracking
    Data storytelling

Today we will learn
    What PowerBI is:
    How to load data
    How to create first dashboard visuals

Learning Objectives
    Understand Power BI workflow
    Import Excel dataset into Power BI
    Create Basic Visuals (Bar, Pie, Card)
    Understand dashboard thinking

What is Power BI?
    Power BI = Tool to convert data → visuals → insights → decisions

    Power BI Desktop    Development tool
    Power BI Service    Cloud dashboard sharing
    Power BI Mobile     Mobile dashboard viewing

PowerBI Workflow
    Step 1 → Import Data
    Step 2 → Clean Data
    Step 3 → Create Visuals
    Step 4 → Build Dashboard
    Step 5 → Share Insights


Hands-On

sales_data_india.xlsx

Sheet: sales_data
| Order_ID | Date   | City      | Product     | Category    | Sales_Amount | Quantity |
| -------- | ------ | --------- | ----------- | ----------- | ------------ | -------- |
| 1        | 01-Jan | Pune      | iPhone 14   | Mobile      | 80000        | 1        |
| 2        | 02-Jan | Mumbai    | Samsung S23 | Mobile      | 70000        | 1        |
| 3        | 03-Jan | Bangalore | Dell Laptop | Laptop      | 65000        | 1        |
| 4        | 05-Jan | Pune      | Earbuds     | Accessories | 3000         | 2        |
| 5        | 06-Jan | Delhi     | HP Laptop   | Laptop      | 60000        | 1        |
| 6        | 07-Jan | Mumbai    | iPhone 14   | Mobile      | 80000        | 1        |
| 7        | 09-Jan | Pune      | Earbuds     | Accessories | 3000         | 3        |
| 8        | 10-Jan | Bangalore | Samsung S23 | Mobile      | 70000        | 1        |


Step 1 – Open Power BI Desktop

Step 2 – Import Excel Data
    Home → Get Data → Excel → Select File → Load

Step 3 – Check Data
    Go to Data View (table icon)
    Verify columns:
        Date
        City
        Product
        Sales_Amount    

    If everything looks correct → go back to Report View

Step 4 – Create Visual 1 (Total Sales Card)
    Now we create Total Revenue.

    Steps
        In Visualizations panel
        Click Card Visual

    A blank card appears.

    Now drag:
        Sales_Amount → Card
        Power BI automatically calculates Sum

        You will see something like:
            Total Sales = 431000
            This is your first KPI.

Create Visual 2 – Sales by City
    Now we create a Bar Chart.
    Steps
        Click Clustered Bar Chart

    Drag fields:
        Axis → City
        Values → Sales_Amount

    Now Power BI shows:
        City vs Sales.

    Example:
        Pune
        Mumbai
        Bangalore
        Delhi

    You can instantly see top performing city.  

Create Visual 3 – Category Sales
    Now create Pie Chart.

    Steps
        Click Pie Chart

    Drag:
        Legend → Category
        Values → Sales_Amount

    Now Power BI shows percentage like:
        Mobile
        Laptop
        Accessories
    This is category contribution.

Create Visual 4 – Quantity by Product
    Now we create Column Chart.

    Steps:
        Click Clustered Column Chart

    Drag:
        Axis → Product
        Values → Quantity

    Now you see:
        Which product sells most.



Arrange Dashboard
    Resize visuals like this:
    [ Total Sales ]
    [ Sales by City ]   [ Category Pie ]
    [ Quantity by Product ]

    Now you have your first dashboard.

Real Business Thinking    
    Example insights:

        If Pune sales high
        → Increase marketing in Pune.

        If Mobile category highest
        → Stock more mobiles.

        If Accessories low
        → Offer bundle discounts.

Assignment 1 (Basic)
    Create:
        Total Sales Card
        Sales by City Chart

Assignment 2 (Intermediate)
    Create:
        Category Pie Chart
        Quantity by Product Chart        

What We Will Learn Next Session:
    Next class we will learn:
        Filters
        Slicers
        Interactive dashboards
        Top N analysis
        Time-based sales analysis    