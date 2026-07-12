Model Optimization

we have learned:
    Data Modeling
    Relationships
    Calendar Tables
    Hierarchies    

Model Optimization
    In real projects, datasets may contain:
        Hundreds of columns
        Millions of rows
        Complex calculations

    If the model is not optimized:
        Reports become slow
        Users get confused
        Maintenance becomes difficult

    Best Practices
    Performance Optimization
    Hiding unnecessary columns
    Setting default summarization
    Organizing fields into folders

Learning Objectives
    Optimize a Power BI model
    Improve report usability
    Reduce field clutter
    Configure summarization behavior
    Organize measures and columns professionally

1. What is Model Optimization?

    Model optimization means:
        Making the data model
            faster
            cleaner
            easier to use

    Why important ?
        Imagine a report with:
            250 columns
            50 Tables
            100 Measures

        users will struggle to find fields
        Optimization helps keep reports professional.

        Good dashboards start with a good model
    
2. Best Practices
    Best Practice 1
        Hide technical columns
            CustomerID
            ProductID
            RowNumber

        Users don't usually need these in reports

    Best Practice 2
        Keep meaningful names

        tbl_sales_final_v2  Bad Names
        Sales  Good

    Best Practice 3
        Use folders for organization
        Sale Metrics
            Total Sales
            Total Profit

        Date Metrics
            YTD Sales
            MTD Sales

    Best Practice 4
        Remove unused columns
        Unused columns consume memory

        Only keep what the business needs

3. Performance Optimization
   Common Performance Issues
    Problem	                Result
    Too many columns	    Larger model
    Too many visuals	    Slow reports
    Complex calculations	Longer refresh
    Unused data	            Waste memory         

    Optimization Tips:
        Remove unused columns
        use proper data types
        hide technical fields
        use star schema
        reduce duplicate data
    
    Performance optimization becomes critical in enterprise projects



Hands-On
    Create Sample Dataset
        CustomerID,CustomerName,Region,Product,Sales,Profit
        C001,Amit Sharma,West,Laptop,45000,8000
        C002,Priya Singh,East,Mobile,30000,6000
        C003,Rahul Verma,South,Tablet,25000,5000
        C004,Sneha Iyer,North,Sofa,50000,10000
        C005,Arjun Patel,West,Chair,12000,2000

        ModelOptimization.xlsx

    Import Dataset
        Home -> get data -> excel workbook
        select: ModelOptimization.xlsx

        Click: Load

    Open Model View
        Model View - We will optimize the model from model view


Hands-On 1: Hide unnecessary columns
    Why ?
        Users don't need every column
            CustomerID

            it is useful for Relationships but ot for reporting

        In Fields Pane:
            Find: CustomerID
            RC: CustomerID
            Choose: Hide in Report View

            Column becomes gray

            Column is not deleted
            it still works for relationships
            DAX 
            Filters

        We hide technical columns but keep them available internally

