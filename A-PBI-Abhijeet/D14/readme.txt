In the previous session, we learned:
    Calendar Tables
    Date Tables
    Time Intelligence foundation


Hierarchies
    Hierarchies make reports interactive and user-friendly

    They allow users to:
        Drill down into details
        Drill up to summary level
        Analyze data step by step

    Examples:
        Year -> Quarter -> Month -> Day
        Category -> Product
        Country -> State -> CIty

    Today we will understand:
        Drill Down
        Drill Up
        Creating Date Hierarchy
        Creating Product Hierarchy

Learning Objectives:
    Understand hierarchies
    Explain Drill Down and Drill Up
    Create Date Hierarchies
    Create Product Hierarchies
    Build interactive visual analysis

1. What is Hierarchy ?
    Hierarchy organizes data into levels.

    Date Hierarchy
        Year
        └── Quarter
            └── Month
                └── Day

    Product Hierarchy
        Category
        └── Product

    Why Hierarchies Matter
        Simplify analysis
        Enable drill operations
        Create interactive dashboards

    Hierarchies improve report navigation and user experience.

2. Drill Down
    Drill Down moves from summary level to detailed level.
        2024 Sales
            ↓
        Quarter Sales
            ↓
        Monthly Sales

    Analyze trends deeply
    Explore detailed information

    Drill Down helps users investigate data step by step.


3. Drill Up
   Drill Up moves from detailed level back to summary level

      Month
        ↑
     Quarter
        ↑
       Year

    Drill Up gives summarized business view.

Hands-On Practical
    Create Dataset in Excel
        Open Excel
            Create columns:
            | OrderDate | Category | Product | Sales |

        Copy Dataset
            OrderDate,Category,Product,Sales
            2024-01-05,Technology,Laptop,45000
            2024-01-15,Technology,Mobile,30000
            2024-02-10,Furniture,Chair,12000
            2024-02-20,Furniture,Table,25000
            2024-03-05,Office Supplies,Pen,5000
            2024-03-25,Office Supplies,Notebook,8000
            2024-04-10,Technology,Tablet,28000
            2024-04-18,Furniture,Sofa,50000        

    Save Excel File: HierarchyData.xlsx

    Open Power BI: Blank Report

    Import Dataset
        Home - Get Data - ExcelWorkbook
        Select: HierarchyData.xlsx
        Select: Sheet1
        Click: Load

    Verify Date Type
        Goto: Data View
        Check OrderDate
        Be: Date Type

HANDS-ON 1: Create Date Hierarchy

    Create hierarchy:
        Year → Quarter → Month → Day

    Go to:
        Report View

    Create:
        Column Chart

    Drag:
        OrderDate
            To:
        Axis

    Power BI automatically creates:
        Year
        Quarter
        Month
        Day hierarchy

HANDS-ON 2: Drill Down
    Move from Year to Month details.
    Look at top-left corner of visual.
        You will see icons:
            Drill Down
            Drill Up
            Expand

    Click
        Drill Down Icon
        Then click bar chart.


    View changes:
        Year → Quarter

    Click again:
        Quarter → Month

    We are now drilling into detailed data


HANDS-ON 4: Create Product Hierarchy Manually
    Goal
        Create:
            Category → Product
    Go to:
        Fields Pane
    Right-click:
        Category
    Select:
        Create Hierarchy
    Expected Result
        New hierarchy created.

    Rename Hierarchy
        Rename as:
            Product Hierarchy


Use Product Hierarchy in Visual

    Create:
        Bar Chart
    
    Drag:
        Product Hierarchy

    To:
        Axis
    
    Drag:
        Sales
    To:
        Values

    Drill Down
        Click:
            Drill Down
    Expected Result
        Category → Product