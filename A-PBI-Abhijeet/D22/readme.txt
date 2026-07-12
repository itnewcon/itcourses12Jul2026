Tables and Matrix

Column Charts
Bar Charts
Pie Charts
Line Charts

Table Visual and Matrix Visual

If you open any corporate dashboard, you will almost always find tables 
and matrices because business users love detailed reports.

We will also learn Conditional formatting, which helps us hightlight important values automatically.

you will be able to build Professional reports that hightlight top performers and make data
easier to analyze

Learning Objectives
    Create Table Visuals
    Create Matrix visuals
    Understand difference between Table and Matrix
    Apply Conditional Formatting
    Hightlight top-performing regions and categories
    Build business-style reports

What is a Table Visual?

    A Table displays data in rows and columns.
    Example:
        Region	Category	    Sales
        West	Furniture	    12000
        East	Technology	    45000
        South	Office Supplies	2000

    Features
        Simple
        Easy to read
        Shows detailed records
        Similar to Excel      

    When to Use?

        Use when:

        Users want detailed data
        Auditing records
        Exporting reports

What is a Matrix Visual?
    A Matrix is like a Pivot Table in Excel.
    Example:
        Region	Furniture	Technology	Office Supplies
        East	50000	    45000	    5000
        West	12000	    30000	    3000

    Features
        Rows
        Columns
        Aggregation
        Drill-down

    Matrix is Power BI's version of Excel Pivot Table.


Table vs Matrix
                    Table       Matrix
    Detailed Rows   Yes         Limited
    Pivot Style     No          Yes
    Drill Down      No          Yes
    Subtotals       No          Yes
    Grand Totals    No          Yes

Conditional Formatting ?
    changes :
        BgColor
        FontColor
        Data bars
        Icons

        based on values

Business Benefits
    Managers immediately see:
        Best Performers
        Poor Performers
        Risks
        Opportunities


STEP 1: Create Excel Dataset
    Open Excel.
    Create:
        Region	Category	Product	Sales	Profit

    Region,Category,Product,Sales,Profit
    West,Furniture,Chair,12000,2000
    East,Technology,Laptop,45000,8000
    South,Office Supplies,Pen,2000,500
    North,Furniture,Table,15000,3000
    West,Technology,Mobile,30000,6000
    East,Office Supplies,Notebook,5000,1200
    South,Furniture,Sofa,40000,9000
    North,Technology,Tablet,25000,5000
    West,Office Supplies,Marker,3000,700
    East,Furniture,Bed,50000,10000

    Save File: table_matrix.xlsx

STEP 3: Import into Power BI
    Open Power BI
    Click Home
    Click Get Data
    Select Excel Workbook
    Select file
    Click Load    

Verify

Fields Pane should show:

Sales
   Region
   Category
   Product
   Sales
   Profit


Create Table Visual
    Display all sales records

Step 1 : Click blank area on report canvas
Step 2 : In visualizations pane click:
         Table - icon lookes like small grid

Step 3 : A blank table appears
    from fields pane drag:  
        Region into table

Step 4:
    Drag category into table

Step 5:
    Drag product into table

Step 6:
    Drag Profit into table

    Expected Result
    Region	Category	Product	Sales	Profit
    West	Furniture	Chair	12000	2000
    East	Technology	Laptop	45000	8000
    ...	...	...	...	...


HANDS-ON 2: Create Sales Matrix
    Goal
        Create a Pivot Table style report.

    Step 1
        Click blank area.

    Step 2
        Select:
            Matrix Visual
            Icon looks similar to a table with highlighted cells.

    Step 3
        A blank matrix appears.

    Step 4
        Drag:
            Region
            to:
            Rows

    Step 5
        Drag:
            Category
            to:
            Columns

    Step 6
        Drag:
            Sales
            to:
            Values

    Expected Result
        Region	Furniture	Technology	Office Supplies	Total
        East	50000	    45000	    5000	        100000
        West	12000	    30000	    3000	        45000
        South	40000	    0	        2000	        42000
        North	15000	    25000	    0	            40000



HANDS-ON 3: Enable Totals
    Step 1 Select Matrix Visual.

    Step 2
    Click: Format Visual

    Step 3

    Expand: Subtotals

    Turn: ON

    Step 4

    Expand: Grand Total

    Turn: ON

    Matrix now shows totals automatically.


HANDS-ON 4: Highlight Top Performers
    Goal
        Highlight high sales values.

    Step 1
        Select Matrix Visual.

    Step 2
        In Values section locate: Sales

    Step 3
        Click dropdown beside Sales.

    Step 4
        Select:
            Conditional Formatting
            →
            Background Color

    Step 5
        Choose: Color Scale
    Step 6
        Set:

            Minimum:
            Red

            Maximum:
                Green

    Step 7
        Click: OK
        Expected    Result
            Sales   Value	Color
            50000	Green
            45000	Light Green
            25000	Yellow
            2000	Red


HANDS-ON 5: Highlight Top Profit Values
    Step 1
        Select Table Visual.

    Step 2
        Click dropdown beside:
        Profit

    Step 3
        Select:
        Conditional Formatting
        →
        Data Bars

    Step 4
        Click: OK
        Result
        Profit column now displays bars showing performance visually.




