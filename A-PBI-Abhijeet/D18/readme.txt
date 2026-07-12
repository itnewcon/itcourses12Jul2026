Logical Functions

We learned:
    Introduction DAX
    Measures
    SUM, AVERAGE, COUNT, DISTINCTCOUNT

Today, we will learn how Power BI makes decisions using DAX.

Suppose management asks:
    Which products are High Sales products?
    Which products need attention?
    How do we classify sales into categories?
    How do we evaluate multiple conditions?

Today we will learn:
    IF
    SWITCH
    AND
    OR


Learning Objectives
    Understand logical functions in DAX
    Use IF statements
    Use SWITCH for multiple conditions
    Apply AND and OR operators
    Create business classifications using DAX

IF Function
    Performs one action if a condtion is true and another if it is false

    IF(condition, value_if_true, value_if_false)

    If SalesAmount is greater than 30,000
        High Sales
    Otherwise:
        Normal Sales


    SalesAmount	Category
    45000	    High Sales
    12000	    Normal Sales

    if is the most commonly used logical function.


SWITCH Function
    Purpose
        Evaluates multiple conditions more neatly than nested IF statements.

        SalesAmount	Category
        Above 40,000	Premium
        Above 20,000	Standard
        Otherwise	    Basic


    Use SWITCH when there are many conditions

Hands-On
Goal: Categorize products based on sales amount

STEP 1: Create Dataset in Excel
Product,Region,SalesAmount
Laptop,West,45000
Mobile,East,30000
Tablet,South,25000
Chair,North,12000
Bed,West,50000
Sofa,East,35000
Notebook,South,5000
Pen,North,2000

Save the file: LogicalFunction.xlsx

Import into Power BI
    Select the sheet. Load.


Check The Table Name

HANDS-ON 1: Categorize Products Using IF
    Goal
        Create:
        SalesAmount	        Category
        Greater than 30000	High Sales
        Otherwise	        Normal Sales

