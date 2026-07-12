

So far, we've learned how to create:

Charts
Tables
Matrix Reports
KPI Cards
Gauge Charts
Slicers
Filters

we'll explore advanced visualizations that help us analyze 
geographical data, category-wise performance, and changes in profit.



These visuals are widely used in sales, logistics, banking, retail,
 healthcare, and supply chain dashboards.

Today we will learn:

Map Visual
Treemap
Waterfall Chart

By the end of this session, you will be able to build interactive geographical 
dashboards and advanced business reports.


Create Map visuals
Plot data by City
Create Treemap visuals
Analyze category contribution
Create Waterfall Charts
Understand profit increase and decrease



1. What is a Map Visual?

    A Map Visual displays data on a geographical map using locations such as:

    Country
    State
    City
    Postal Code
    Latitude & Longitude

    Each location is represented by a bubble.

    The bubble size usually represents a measure like:

    Sales
    Profit
    Quantity

A company wants to know:

    Which cities generate the highest sales?
    Instead of reading a table, the manager can view bubbles on a map.

    Larger bubbles represent higher sales.

    When Should We Use a Map?
        Use a Map when your data contains:
            City
            State
            Country
            Latitude
            Longitude

        Examples:
            Sales by City
            Customers by State
            Revenue by Country
            Delivery Locations


2. What is a Treemap?

    A Treemap displays data as colored rectangles.

    The size of each rectangle represents the value.

    Example:
        Technology = Largest Sales
        Furniture = Medium Sales
        Office Supplies = Small Sales

    The larger the rectangle, the higher the value.

    Business Uses

    Treemaps help answer questions like:
        Which category contributes the most sales?
        Which department generates the highest revenue?
        Which product group has the highest profit?

3. What is a Waterfall Chart?
    A Waterfall Chart shows how values increase and decrease over time or 
    across categories.
    Example:

        Starting Profit
            +
        Sales Increase
            -
        Discount
            -
        Returns
            +
        Final Profit

    It helps managers understand how they reached the final value.
    Business Uses
        Monthly Profit Analysis
        Revenue Growth
        Expense Analysis
        Budget Tracking



STEP 1: Create Excel Dataset

Open Microsoft Excel.

Create the following columns:

OrderDate	City	Region	Category	Sales	Profit

Copy the data below:

OrderDate,City,Region,Category,Sales,Profit
2024-01-05,Mumbai,West,Furniture,12000,2000
2024-01-10,Delhi,North,Technology,45000,8000
2024-01-12,Chennai,South,Office Supplies,2000,500
2024-02-01,Bengaluru,South,Furniture,15000,3000
2024-02-05,Pune,West,Technology,30000,6000
2024-02-10,Kolkata,East,Office Supplies,5000,1200
2024-03-01,Hyderabad,South,Furniture,40000,9000
2024-03-05,Ahmedabad,West,Technology,25000,5000
2024-03-10,Jaipur,North,Office Supplies,3000,700
2024-03-15,Lucknow,North,Furniture,50000,10000
2024-04-01,Surat,West,Technology,22000,4500
2024-04-10,Kochi,South,Furniture,18000,3500
STEP 2: Save the File

Save as:

Day25_AdvancedVisuals.xlsx
STEP 3: Import Data
Open Power BI Desktop.
Home → Get Data → Excel Workbook.
Select Day25_AdvancedVisuals.xlsx.
Click Load.
Verify

The Fields pane should contain:

Sales
   OrderDate
   City
   Region
   Category
   Sales
   Profit





HANDS-ON 1: Plot Sales by City (Map Visual)
Goal

Display sales on a map using city locations.

Step 1

Click a blank area on the report canvas.

Step 2

In the Visualizations pane, click the Map visual (globe icon).

A blank map appears.

Step 3

Drag:

City

to:

Location
Step 4

Drag:

Sales

to:

Bubble Size

(or Size, depending on your Power BI version).

Step 5

(Optional)

Drag:

Profit

to:

Tooltips

Now, when you hover over a city, you will see:

City
Sales
Profit
Expected Result

The map displays bubbles over:

Mumbai
Delhi
Pune
Bengaluru
Chennai
Hyderabad
Kolkata
Ahmedabad
Jaipur
Lucknow
Surat
Kochi

Larger bubbles indicate higher sales.