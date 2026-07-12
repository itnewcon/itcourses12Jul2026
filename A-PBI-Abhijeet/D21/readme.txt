Basic Charts

Until now, we have focused on:
    Importing data
    Cleaning data
    Data modeling
    DAX calculations
    Time Intelligence

Data Visualization
    A report becomes valuable only when people can understand the data quickly.

    Charts help us:
        Compare performance
        Find trends
        Identify top performers
        Present insights visually

    Today we will learn four fundamental charts:
        Column Chart
        Bar Chart
        Pie Chart
        Line Chart

    These charts are used in almost every Power BI dashboard


Learning Objectives
    Create Column Charts
    Create Bar Charts
    Create Pie Charts
    Create Line Charts
    Customize visualizations
    Build business reports from scratch



1. Column Chart

    Purpose
        Compare values across categories.

        Example:
        
        Sales by Region
        Region	Sales
        West	95000
        East	65000
        South	30000
        North	140

    When to Use?
        Use when:
            Comparing categories
            Comparing products
            Comparing regions

2. Bar Chart
    Purpose
    Same as Column Chart but horizontal.

    Best for:
        Long category names
        Ranking analysis


3. Pie Chart
    Purpose
    Show contribution to total.

    Example:
    Sales Share by Category
    Category	    Sales
    Technology	    100000
    Furniture	    97000
    Office Supplies	70


    When to Use?
        Use when:
            Showing percentages
            Showing contributions
            Showing market share


4. Line Chart
    Purpose
    Show trends over time.

    Example:
    Monthly Sales

        Month	Sales
        Jan	    45000
        Feb	    30000
        Mar	    25000
        Apr	    12000
        May	    50000

    When to Use?
    Use when:
        Showing trends
        Showing growth
        Time analysis





HANDS-ON SESSION
STEP 1: Create Excel Dataset
    Open Excel.
    Create:
        OrderDate	Region	Category	Sales	Profit

    Copy:
        OrderDate,Region,Category,Sales,Profit
        2024-01-05,West,Furniture,12000,2000
        2024-01-10,East,Technology,45000,8000
        2024-01-12,South,Office Supplies,2000,500
        2024-02-01,North,Furniture,15000,3000
        2024-02-05,West,Technology,30000,6000
        2024-02-10,East,Office Supplies,5000,1200
        2024-03-01,South,Furniture,40000,9000
        2024-03-05,North,Technology,25000,5000
        2024-03-10,West,Office Supplies,3000,700
        2024-03-15,East,Furniture,50000,10000

    STEP 2: Save File
        Save as:
        Day21_Charts.xlsx

    STEP 3: Import into Power BI
        Open Power BI
        Home → Get Data
        Excel Workbook
        Select file
        Click Load

    STEP 4: Verify Data
        Fields Pane:
            Sales
                OrderDate
                Region
                Category
                Sales
                Profit
HANDS-ON 1: Sales by Region (Column Chart)
    Goal
        Display sales for each region.

    Step 1
        Click blank area on report.

    Step 2
        In Visualizations Pane click:
            Clustered Column Chart
            (Vertical bars)

    Step 3
        Drag:
            Region

        to:
            X-axis
    Step 4
        Drag:
            Sales

        to:
            Y-axis
    
    Expected Result
        Region	Sales
        West	45000
        East	100000
        South	42000
        North	40000

    Vertical bars appear.






HANDS-ON 2: Profit by Category (Bar Chart)
Goal

Compare profit by category.

Step 1

Click blank area.

Step 2

Select:

Clustered Bar Chart

(Horizontal bars)

Step 3

Drag:

Category

to:

Y-axis
Step 4

Drag:

Profit

to:

X-axis
Expected Result

Horizontal bars show profit by category.

HANDS-ON 3: Sales by Category (Pie Chart)
    Goal
    Show contribution of each category.

    Step 1
        Click blank area.

    Step 2
        Select:
            Pie Chart

    Step 3
        Drag:
            Category
            to:
            Legend

    Step 4
        Drag:
            Sales

        to:
            Values

    Expected Result
        Pie slices display:
            Technology
            Furniture
            Office Supplies

HANDS-ON 4: Monthly Trend (Line Chart)
    Goal : Display sales trend over time.

    Step 1
        Click blank area.

    Step 2
        Select:
            Line Chart
    
    Step 3
        Drag: OrderDate

        to: X-axis
    
    Step 4
        Drag: Sales

        to: Y-axis
    
    Step 5

    If hierarchy appears: Click dropdown beside OrderDate.

    Choose: OrderDate

    instead of: Date Hierarchy
    
    Expected Result
    Line chart displays sales trend across months.




HANDS-ON 5: Format Charts
    Step 1
        Select chart.

    Step 2
        Click:
        Format Visual
        (Paint Roller Icon)

    Step 3
        Modify:

        Title
        Turn ON

        Change to:
        Sales by Region
        Data Labels

        Turn ON
        Background

        Optional
        Visual Border

        Turn ON
        Professional Dashboard Layout

    Place visuals:

        +-------------------+-------------------+
        | Sales by Region   | Profit by Category|
        +-------------------+-------------------+

        +-------------------+-------------------+
        | Sales Pie Chart   | Monthly Trend     |
        +-------------------+-------------------+





