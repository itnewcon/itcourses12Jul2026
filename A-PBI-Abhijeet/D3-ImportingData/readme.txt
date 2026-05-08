we will learn one of the most important concepts in Power BI — importing data

No data = No dashboard

every PBI project starts with connecting to data sources.

We will learn:
    Supported data sources
    Import vs Direct Query
    Data refresh concepts
    And perform complee hands-on excel

Learning Objectives
    Understand different data sources supported by Power BI
    Import Mode and Direct Query Mode
    Understand how data refresh works
    import excel data into PBI
    Use the navigator window
    select and load sheets properly

Tool ? PBI

Supported Data Sources
    Power BI can connect to many types of data sources

    Common data sources
        Excel
        CSV
        XML
        JSON
        PDF

    Databases
        SQL Server
        MySQL
        Oracle
        PostgreSQL

    Cloud Sources
        Azure
        Google Analytics
        SharePoint

    Online Services
        Salesforce
        Dynamic 365

    PBI is powerful because it can combin data from multiple systems into one dashboard.

Import vs Direct Query
    Import Mode
        In import mode, data is copied into PBI memory
    
    Advantages
        Faster Performance
        Better visualization speed
        Full DAX support

    Disadvantages
        Data size limitation
        Requires refresh

Direct Query Mode
    In Direct Query, PBI does not store data internally

    Instead, it queries the database live whenever users interact with report 

    Advantages
        Real-time data
        No large memory usage

    Disadvantages
        Slower Performance
        Limited transformations


    Feature	                Import	Direct Query
    Speed	                Fast	Slower
    Data Stored in PBI	    Yes	    No
    Real-Time Data	        No	    Yes
    Performance	            Better	Depends on DB           

    For beginners and most projects, import mode is commonly used.


Data Refresh Concepts
    When source data changes, PBI reports must also update

    This process is called:
        Data Refresh

    Types of Refresh
        manual Refresh
            user clicks refresh button

        scheduled refresh 
            automatic refresh at specific times


    Example:
        if excel data changes tomorrow, PBI must refresh to show updated values.

            

Dataset we are using:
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

Step 1 - Open Excel
    Paste the dataset
    Save File as: SalesData.xlsx

    Make sure headers are properly aligned
    Each value should appear in its own column

Step 2 - Open PBI Desktop ( download powerbi desktop )
    Launch Power BI
    Select Blank Report

Step 3 - Connect PowerBI to Excel
    HOme
        Get Data
            Excel Workbook
                Click Connect

    This is how PBI connects to external files


Step 4 - Select Excel File
    Browse to: SalesData.xlsx

    Click Open

Step 5 - Understand navigator Window
    it will show all sheets and tables available inside the Excel file

    Sheet names
    Previous data
    Table selection

    Always verify the preview before loading data

Step 6 - Select Required Sheet
    Activity
        Select Sheet1
        Preview data

    Verify:
        OrderDate
        Region
        Category
        Product
        Sales
        Profit
        Quantity

Step 7 - Load Data
    Click: Load

    PBI is now importing data into memory


Step 8 - Observe Fields Pane
    Look at the right side
        Table Name
        Columns

Step 9 - Verify Data Types
    Go to:
        Data View
            OrderDate -> Date
            Sales -> Whole Number
            Profit -> Whole Number
            Quantity -> Whole Number
        
        Correct data types are extremely important for analysis
    
Step 10 - Create Quick Visual
    Create Sales by Region Chart
        Select Column Chart
        Drag:
            Region -> X axis
            Sales -> Y axis    

    Your imported data is now ready for analysis.


Step 11 - Save Project
    Ctrl + S

    assignment3.xlsx
    