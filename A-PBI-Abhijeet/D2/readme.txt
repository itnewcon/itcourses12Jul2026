PowerBI Interface Deep Dive

We understood what business intelligence is and explored PBI basics.

Today, we will go deeper into the PBI interface so you become completely comfortable navigating the tool.

Use menus, panes, customize your report and import your first dataset.

Learning Objectives:
    Understand the Home Ribbon and its options
    Use Visualization, Fields, and Filters panes effectively
    Work with the Properties panel for formatting
    Navigate all menus confidently
    customize report themes
    save PBI projects
    import a sample dataset and start building reports

1. Home Ribbon  
    Home Ribbon as your control center
        Get Data - Import data from Excel, SQL, CSV etc.
        Transform Data - Opens Power Query for cleaning
        Refresh - Reload Data
        New Measure - Create report to PBI Service
        Enter Data - Create manual tables

    Whenever you start a new project, your journey begins with 'Get Data'

2. Visualization Pane
    Chart Types (Bar, Column, Pie, Line, Map etc)
    Field section for drag-and-drop
    Formatting options

    Select a chart -> Drag fields -> Visualization is created instantly

3. Fields Pane
    This pane shows your data

    Contains:
        Tables
        Columns
        Measures

    Example:
        Sales Table
            Sales Amount
            Region
            Date

    Note: If you don't see your data here, you can not build visuals

4. Filters Pane
    This is where you control what data is shown

    Types of Filters:
        Visual-level filter - affects one chart
        Page-level filter - affects entire page
        Report-leve filter - affects all pages

    Example:
        Filter Region = "India"

5. Properties Panel
    This is where you make your dashboard look professional

    You can control:
        Colors
        Fonts
        Titles
        Background
        Borders

    Note: Data Tells the story, but design makes it understandable

Sales Data : 
    Use for:
        Importing data
        Creating charts
        Filters & slicers
        Basic dashboard

    Open Excel
    Copy the dataset I shared
    Paste into Excel
    Click File → Save As → Excel Workbook (.xlsx)
    Name it:SalesData.xlsx

OrderDate,Region,Category,Product,Sales,Profit,Quantity
2024-01-05,West,Furniture,Chair,12000,2000,5
2024-01-10,East,Technology,Laptop,45000,8000,3
2024-01-12,South,Office Supplies,Pen,2000,500,20
2024-02-01,North,Furniture,Table,15000,3000,2
2024-02-05,West,Technology,Mobile,30000,6000,4
2024-02-10,East,Office Supplies,Notebook,5000,1200,10
2024-03-01,South,Furniture,Sofa,40000,9000,1
2024-03-05,North,Technology,Tablet,25000,5000,3
2024-03-10,West,Office Supplies,Marker,3000,700,15
2024-03-15,East,Furniture,Bed,50000,10000,2



Step 1: Open PBI    
    Click Blank Report

Step 2: Navigate All Menus
    click each tab:
        Home
        Insert
        Modeling
        View
        Optimize

Step 3: Explore Visualization Pane
    Click different chart icons
    Observe blank chart creation

    Note: Every chart starts empty - data brings to life.

Step 4: Fields Pane
    Notice it's empty initially
    This means no data loaded yet.

Step 5: Explore Filters Pane
    Click Filters Pane
    Observer Visual, Page, Report sections

Step 6: Customize Theme
    Go to View tab
    Click Themes
    Select any theme (Dark, Colorful)

    Note: Theme helps maintain consistent design across your dashboard

Step 7: Save your project
    Ctrl + S

    Note: Always save your work

Step 8: Import Sample Dataset
    Home -> Get Data -> Excel
    Select sample file (sales_data.xlsx)
    Select sheet
    Click Load

Step 9: Observe Data Loaded
    Check Fields Pane -> Data appears
    Go to Data View -> See rows
    Go to Model View -> See table structure

Step 10: Create Your First Visual
    Select Bar Chart
    Drag:
        Axis -> Region
        Values -> Sales

    Note: Just like that - you have created your first chart using real data.
