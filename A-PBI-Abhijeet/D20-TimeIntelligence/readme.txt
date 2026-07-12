Time Intelligence
    Until now, we have learned how to:

    Import and clean data
    Build relationships
    Create measures using DAX
    Use logical functions
    Apply filter functions

Businesses constantly ask questions such as:
    How much sales have we made so far this year?
    How much sales have we made this month?
    How does this year's performance compare with last year?

    Power BI answers these questions using Time Intelligence functions.


you'll be able to build reports that compare performance across different periods

Learning Objectives:
    ✓ Understand Time Intelligence

    ✓ Explain YTD, MTD, and Previous Year calculations

    ✓ Create a Date Table

    ✓ Mark a Date Table correctly

    ✓ Build Year-to-Date measures

    ✓ Compare current sales with previous year sales

    ✓ Display comparisons using Cards and Tables


What is Time Intelligence?
    Time Intelligence means:
        Performing calculations across dates and time periods.

    Total Sales This Year
    Sales This Month
    Sales Last Year

Why is it Important?
    Businesses track performance using time.

    Manager Asks:
        Are we doing better than last year ?
        Did sales improve this month ?
        What is our progress this year ?

    Time Intelligence answers these questions.

1. YTD (Year-To-Date)
    Meaning
        From the beginning of the current year up to today.

    If todays date is:
        17 June 2026
    
    YTD includes:
        1 Jan 2026 -> 17 Jun 2026


    If sales are:

    Month	Sales
    Jan	    10,000
    Feb	    15,000
    Mar	    20,000

    YTD after March:
    45,000

    YTD shows our progress toward the annual goal.

2. MTD (Month-To-Date)
    From the beginning of the current month until today.
    MTD helps monitor monthly performance

3. Previous Year
   Calculates values from the same period in the previous year

   current Year:
    2025 Sales = 5,00,000

   previous year:
    2024 Sales = 6,00,000

    Comparison helps identify growth.

    Previous Year calculations are used in almost every executive dashboard.


STEP 1: Create Excel Dataset
    Open Excel.
    Create the following columns:
        OrderDate	Product	SalesAmount

    Copy this data:
        OrderDate,Product,SalesAmount
        2024-01-05,Laptop,45000
        2024-02-10,Mobile,30000
        2024-03-15,Tablet,25000
        2024-04-20,Chair,12000
        2024-05-25,Bed,50000
        2025-01-08,Laptop,47000
        2025-02-12,Mobile,32000
        2025-03-18,Tablet,28000
        2025-04-22,Chair,15000
        2025-05-28,Bed,55000

STEP 2: Save File

    Save as:
        Day20_TimeIntelligence.xlsx

STEP 3: Import into Power BI
    Click:
    Home → Get Data → Excel Workbook

    Select:
    Day20_TimeIntelligence.xlsx

    Click:
    Load        

STEP 4: Verify Table Name

STEP 5: Create Total Sales Measure

    Click: Modeling → New Measure

    Type:

    Press Enter.

    Verify
        Create Card Visual.

        Drag: Total Sales

        Expected Result: 339000

STEP 6: Create Date Table
    Click:
    Modeling → New Table

    Type:
    Press Enter.

What Happens?
    A new table appears:  Calendar
    containing all dates from:
    1 Jan 2024
    to
    31 Dec 2025


STEP 7: Mark as Date Table
    Click:
    Calendar

    Select:
    Table Tools → Mark as Date Table

    Choose:
    Date

    Click:
    OK

STEP 8: Create Relationship
    Go to:
    Model View

    Drag:
    Calendar[Date]

    onto:
    Sales[OrderDate]

    Expected Result
    Relationship created:
        Calendar → Sales



HANDS-ON 1: Year-To-Date Sales
Goal

Calculate cumulative sales for the current year.

Step 1

Click:

Modeling → New Measure
Step 2

Type:

YTD Sales =
TOTALYTD(
    [Total Sales],
    Calendar[Date]
)
Step 3

Press Enter.

Verify

Create Table Visual.

Add:

Calendar Year
Month
YTD Sales
Expected Result

For 2025:

Month	YTD Sales
January	47,000
February	79,000
March	107,000
April	122,000
May	177,000


HANDS-ON 2: Month-To-Date Sales
    Goal
        Calculate sales accumulated within the month.

    Step 1
        Click:
        Modeling → New Measure
        
    Step 2
        Type:

        MTD Sales =
        TOTALMTD(
            [Total Sales],
            Calendar[Date]
        )
    Step 3
        Press Enter.

    Verify
        Display using Card or Table.
        Observe monthly accumulation.