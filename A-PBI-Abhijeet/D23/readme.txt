Cards and KPIs

how to build executive dashboards using Cards, KPI indicators

What are the total sales?
How much profit did we make?
What is our profit margin?
Have we achieved our sales target?

Cards, KPIs answer these questions quickly.

Learning Objectives
    Understand Card Visuals
    Create KPI indicators
    Build DAX measures for KPIs
    Display Total Sales, Total Profit and Profit Margin
    Compare actual performance against targets


What is a Card?

    A Card visual displays one important value.

    Examples:

    Total Sales
    Total Profit
    Total Customers
    Total Orders

    Example:

    +----------------------+
    |     Total Sales      |
    |                      |
    |      ₹2,27,000       |
    +----------------------+

    A Card helps managers see key numbers instantly.

When to Use Cards?

    Use Cards for:

        Total Sales
        Total Profit
        Total Customers
        Total Orders
        Average Sales
        Revenue

What is a KPI?

    KPI stands for Key Performance Indicator.

    A KPI measures how well a business is performing against a goal or target.

    Examples:
        Sales Target = ₹200,000
        Actual Sales = ₹227,000
        Status = Above Target


What is a Gauge Chart?

    A Gauge Chart is like a speedometer in a car.

    It shows:

    Current value
    Target value
    Progress toward the target

    Example:

    Target = ₹250,000

    Current = ₹227,000

    Progress = 91%

    Managers can immediately see how close they are to the goal.




STEP 1: Create Excel Dataset
    Open Excel.
    Create the following columns:

    Region	Category	Sales	Profit

    Copy this data:
    Region,Category,Sales,Profit
    West,Furniture,12000,2000
    East,Technology,45000,8000
    South,Office Supplies,2000,500
    North,Furniture,15000,3000
    West,Technology,30000,6000
    East,Office Supplies,5000,1200
    South,Furniture,40000,9000
    North,Technology,25000,5000
    West,Office Supplies,3000,700
    East,Furniture,50000,10000
STEP 2: Save File

    Save as:
    Day23_KPI.xlsx

STEP 3: Import into Power BI
    Open Power BI Desktop.
    Click Home → Get Data → Excel Workbook.
    Select Day23_KPI.xlsx.
    Click Load.

STEP 4: Verify Table Name

    Look at the Fields pane.
    Suppose the table is named:
    Sales

    If your table is named Sheet1, replace Sales with Sheet1 in every DAX formula.

HANDS-ON 1: Create Total Sales Measure
    Goal: Calculate the total sales.

    Step 1
        Click:
        Modeling → New Measure

    Step 2
        Type:
        Total Sales = SUM(Sales[Sales])

        If your table is Sheet1:
        Total Sales = SUM(Sheet1[Sales])

    Step 3
        Press Enter.










HANDS-ON 2: Display Total Sales Card
    Goal: Show Total Sales in a Card visual.

    Step 1
        Click a blank area on the report canvas.

    Step 2
        In the Visualizations pane, click the Card visual.
        It usually has an icon showing 123 inside a rectangle.
        A blank card appears.

    Step 3
        From the Fields pane, drag:
            Total Sales
            to the Card.
            Expected Result

        The Card displays:
            227000

HANDS-ON 3: Create Total Profit Measure
Step 1

Click:

Modeling → New Measure

Step 2

Type:

Total Profit =
SUM(Sales[Profit])

If your table is Sheet1:

Total Profit =
SUM(Sheet1[Profit])
Step 3

Press Enter.

HANDS-ON 4: Create Profit Margin KPI
Goal

Calculate the profit margin percentage.

Formula

Profit Margin = (Total Profit ÷ Total Sales) × 100

Step 1

Click:

Modeling → New Measure

Step 2

Type:

Profit Margin =
DIVIDE([Total Profit], [Total Sales], 0)

We use DIVIDE() instead of / because it safely handles division by zero.

Step 3

Press Enter.

Step 4

Format as Percentage.

Select the Profit Margin measure.
Go to the Measure tools ribbon.
In the Format dropdown, choose Percentage.
Set Decimal Places to 2.
Expected Result

The Profit Margin should be approximately:

19.69%

Calculation:

Total Sales  = 227000
Total Profit = 44700

44700 ÷ 227000 = 0.1969 = 19.69%
HANDS-ON 5: Display Profit Margin in a Card
Click a blank area.
Insert another Card visual.
Drag:
Profit Margin

onto the Card.

The Card displays:

19.69%









Create Target Achievement Gauge
Goal

Show progress toward the sales target.

Step 1

Click a blank area.

Step 2

In the Visualizations pane, click the Gauge visual.

A blank Gauge appears.

Step 3

Drag the following fields:

Value

Total Sales

Target value

Sales Target

Minimum value

Type:

0

(If your version allows a field, create a measure named Minimum Value = 0 and use it.)

Maximum value

Create a new measure:

Maximum Value =
300000

Drag Maximum Value to the Maximum value field.

Expected Result

The Gauge shows:

Current Value = 227000
Target = 250000
Progress ≈ 91%
Professional Dashboard Layout
+----------------------+----------------------+
|   Total Sales Card   | Total Profit Card    |
+----------------------+----------------------+

+----------------------+----------------------+
| Profit Margin Card   | Sales Target Gauge   |
+----------------------+----------------------+







