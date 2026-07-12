Filter Functions

So far, we have learned:
    Introduction to DAX
    Measures
    Aggregation Functions
    Logical Functions


Filter Functions
    If DAX is the heart of Power BI, then Filter Functions are the brain.

    Because businesses constantly ask questions like:

        What are the sales only for Technology products?
        What are the sales only for the West region?
        Can I calculate sales ignoring user selections?
        Can I override filters applied on the report?

    These questions are answered using:
        CALCULATE()
        FILTER()
        ALL()

Learning Objectives
    By the end of this session, you will be able to:
        Understand Filter Context
        Explain CALCULATE()
        Use FILTER()
        Use ALL()
        Create filter-based measures
        Ignore slicer selections when required

What is Filter Context?

    Filter Context means:

    The conditions applied to a calculation.

    Example:

        Suppose Total Sales is:
            Region	Sales
            West	95,000
            East	65,000
            South	30,000
            North   40,000


    If a user selects:
        Region = West
        then Total Sales automatically becomes:
        95,000

        This is Filter Context.

    Measures change based on filters. This behavior is called Filter Context.


    1. CALCULATE()
        Purpose
        Changes the filter context of a calculation.

        Syntax
            CALCULATE(expression, filter1, filter2,...)
        Example
            Total Sales only for West region.

        CALCULATE is the most important DAX function


    2. FILTER()
        Purpose
            Returns a filtered table based on a condition.

        Syntax
            FILTER(table, condition)
        Example
            SalesAmount greater than 30,000.

        FILTER allows advanced filtering logic

    3. ALL()
        Purpose
        Removes filters from a table or column.

        Example
        Show Total Sales even when slicers are applied.

        ALL helps us ignore filters    

STEP 1: Create Dataset in Excel
    Open Excel
    Create these columns:
        Category	Product	Region	SalesAmount

    Copy the data below:
        Category,Product,Region,SalesAmount
        Technology,Laptop,West,45000
        Technology,Mobile,East,30000
        Technology,Tablet,South,25000
        Furniture,Chair,North,12000
        Furniture,Bed,West,50000
        Furniture,Sofa,East,35000
        Office Supplies,Notebook,South,5000
        Office Supplies,Pen,North,2000
STEP 2: Save File
    Save as:
        Day19_FilterFunctions.xlsx

STEP 3: Import into Power BI      
    Open PBI
    Home->GetData->Excel Workbook
    Select - excel file
    Select the sheet
    Click - Load

Step 4: Verify Table Name
    Sales
        Category
        Product
        Region
        SalesAmount

HANDS-ON 1: Create Total Sales Measure
    Click: Modeling -> New Measure
    Type: formula bar
        Measure = Total Sales = SUM(Sheet1[SalesAmount])

    In Fields Pane New column will be added.

    Card Visual
        Click on Blank Space
        Insert Card Visual
            Find the Card icon

        Add TotalSales to the card
            Drag it onto Card

HANDS-ON 2: Sales for Selected Category
    Find sales only for Technology.
    Modeling → New Measure
        Technology Sales =
            CALCULATE(
                SUM(Sheet1[SalesAmount]),
                Sheet1[Category] = "Technology"
            )                        

        Create a Card Visual.
            Drag Technology Sales to Card

HANDS-ON 3: Sales Greater Than 30,000 (FILTER)
    Goal
        Calculate sales where SalesAmount is greater than 30,000                    

    Modeling → New Measure    

    High Value Sales =
        CALCULATE(
            SUM(Sales[SalesAmount]),
            FILTER(
                Sales,
                Sales[SalesAmount] > 30000
            )
        )

    Create a Card Visual.
            Drag Measure on to Card


HANDS-ON 4: Ignore Slicer Filters Using ALL
    Goal
        Show overall sales even if users apply slicers.

    Modeling → New Measure
    Type: Overall Sales =
            CALCULATE(
                SUM(Sheet1[SalesAmount]),
                ALL(Sheet1)
            )

    Without Slicer:
        Create Card Visual
            Click blank canvas
            Select Card Visual
            Drag:
            Overall Sales

    With Slicer:
        Slicer Visual add
        Drag Category into slicer
        Select Technology

        STEP 6: Observe Difference
            Normal Measure Card
            Total Sales = 100000

            (because it is filtered by slicer)

        Overall Sales Card
            Overall Sales = 204000

            (stays unchanged)

    Normal Measure
        Total Sales respects slicer filters
        ALL() Measure

        means:

        Ignore all filters on the Sales table

        So slicer is ignored.            