Part 1 - Introduction
    Every day you use apps like food delivery, shopping or OTT

        Where does all this data go ?
            if you visited amazon website, it will store country, city, timezone, ip, browser, os
        
        who manages it ?

        Data Engineers come in.

    Role of Data Engineer
        A Data Engineer: 
            A person who builds systems to collect, store, and process data


        Data is Water
        Data Engineer = Pipeline Builder

        Without pipelines -> Water can not reach homes
        Without data engineers -> data can not reach analysts

    Responsibilities
        Collect data
        Clean data
        Store data
        Make data ready for analysis    

    Who prepares data for analysis?
        DE

Part 2 - DE vs DS Analyst
    Many people confuse these roles

    Data Engineer   Builds pipelines
    Data Scientis   Builds ML Models
    Data Analyst    Creates reports


    DE = Builder = Manage Kitchen
    DS = Scientist = Chefs 
    Analyst = Reporter = Explain Dishes to Customers - Presentation

    Who creates dashboards? Analyst - PowerBI tools 

Part 3 - Data Lifecycle
    Data goes through a journey
        This is called Data Lifecycle

        Steps
            Collect  -   go to different shops, bring all ingrdients
            Store    -   put it refrigerators
            Process  -   clean the vegetables, chop it, separate it
            Analyze  -   make a plan 
            Visualize -  presentation 

        Example:
            Food delivery app:
                Order placed
                Stored in DB
                Processed
                Shown in dashboard

        What comes after data collection? Storage

Part 4 - Modern Data Architecture
    Companies don’t use simple databases anymore.

    They use:            
        Modern Data Architecture
        Components
            Data Source (apps, server logs, sql, csv)
            Data Pipeline
            Data Lake / Warehouse
            BI tools

        App → Kafka → Spark → Snowflake → Power BI

        Data flows through multiple systems

        Where is data stored finally? Data Warehouse

Part 5 - Batch vs Streaming
    Data can be processed in 2 ways:
        Batch Processing
            Data processined in chunks
                Example
                    Daily reports
                    Salary processing                  

            Streaming
                real time processing
                Example
                    Live Uber tracking
                    Stock market


            Comparison
                Batch	        Streaming
                Slow	        Real-time
                Large data	    Continuous data

            Which is used in real-time apps? streaming
        
Part 6 - Career Roadmap
    How to become a Data Engineer?

    Roadmap
        Step 1
            SQL (Very important)

        Step 2
            Programming (Python)

        Step 3
            Big Data Tools
                Spark
                Kafka            

        Step 4
            Cloud
                AWS / Azure / Snowflake                

        Step 5
            Projects + Practice                

    Final Roles
        Data Engineer
        Big Data Engineer
        Cloud Data Engineer   

    What is the first skill to learn? SQL                 



    Task:
        Think of any app (Swiggy, Amazon) and explain:
            What data is generated?
            Where is it stored?
            How is it used?    

Interview Questions
    Q1
    What does Data Engineer do?

    Q2
    DE vs DS?

    Q3
    What is data lifecycle?

    Q4
    Batch vs Streaming?


Summary:
    we learned:
        Role of Data Engineer
        Data Engineer vs Data Scientist vs Analyst
        Data lifecycle
        Modern Architecture
        Batch vs Streaming
        Career Roadmap

We go deeper into data formats and storage.        

