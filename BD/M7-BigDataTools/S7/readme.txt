Day 7 – Big Data Visualization
    Importance of Data Visualization
    Types of charts:
        Bar, Line, Pie
        Dashboard concepts

    Introduction to tools:
        Tableau
        Microsoft Power BI
        Apache Superset

Learning Objectives:
    So far we have learned:
        Big Data Processing
        Cloud platforms

        Now comes the most important part:
            How do we present data so people can understand it ?

        That is called Data Visualization.


What is Data Visualization ?
    DV means representing data in graphical form like charts and Dashboards.

Why is it important ?
    Raw data is hard to understand, but visuals make it easy. 

    Benefits:
        Easy to understand
        Quick decision making
        Identify trends
        detect patterns

Instead of reading 10000 rows in Excel:
    show a chart -> Instantnly understand sales trend.

Types of charts 
    Bar Chart
        Use Case
            Compare categories

            Sales by product
            Marks by student

        Each bar represents a category value

    Line Chart
        Use Case:
            Show trends over time

            Sales per month
            Temperature changes

        Line connects data points to show growth or decline

    Pie Chart
        Use case:
            show percentage distribution

        Example:
            Market share
            Budget allocation

        Whole = 100%, divided into parts

    
    Use charts wisely:
        Bar -> Comparison
        Line -> trend
        Pie -> proportion

    
Dashboard
    Dashboard = multiple charts in one screen.

Used by managers to monitor business performance

    Example:
        Sales chart
        Revenue chart
        Region-wise performance

Visualization Tools
    Tool 1: Tableau
        Tableau is one of the most popular Visualization tools

        Features:
            Drag and Drop interface
            Interactive Dashboards
            Fast processing


        Used in:
            Business Analytics
            Reporting

    Tool 2: Microsoft Power BI
        Power BI is Microsofts Visualization tool.

        Features:
            Easy integration with Excel
            Real-time dashboards
            Affordable

        Used in:
            Corporate Reporting
            Enterprise dashboards

    Tool 3: Apache Superset
        Superset is an open-source Visualization tool.

        Features:
            Free
            Web-based
            Works well with big data

        Used in:
            Data Engineering teams
            Big data environments


        Tool Comparison
            Tableau     - Advanced dashboards
            PowerBI     - Business users
            Superset    - Open-source and Big Data


Power BI - Hands On Lab: Data Visualization using Microsoft Power BI

Download Install - Power BI [ i will give you 5 to 10 mins please read and install.]


Objectives:
    Import dataset
    Create charts (bar, line, pie)
    Build a dashboards
    Understand basic PowerBI workflow

Create simple dataset
    Open Notepad/ Excel
        Save as: sales.csv

        Product,Month,Sales,Region
        Laptop,Jan,50000,North
        Mobile,Jan,30000,South
        Tablet,Jan,20000,East
        Laptop,Feb,60000,North
        Mobile,Feb,35000,South
        Tablet,Feb,25000,East
        Laptop,Mar,70000,North
        Mobile,Mar,40000,South
        Tablet,Mar,30000,East

        Save file.

    Open PowerBI
        Open PBI Desktop
        Click: Get Data -> Text/CSV

        Select: sales.csv
        Click: Load

        Note: Data loaded into PBI


    Understand Interface
        Left panel → Tables
        Center → Report canvas
        Right → Fields & Visualizations


Step 3: Create Bar Chart
    Goal: Sales by Product
    Click Bar Chart icon

    Drag:
        Product → Axis
        Sales → Values
     Output
        Bar chart showing product-wise sales

Create Line Chart
    Goal: Sales Trend by Month
    Click Line Chart

    Drag:
        Month → Axis
        Sales → Values
    Output

    Line chart showing monthly trend


Create Pie Chart
    Goal: Sales Distribution by Region
    Click Pie Chart
    Drag:
        Region → Legend
        Sales → Values

    Output
    Pie chart showing region-wise sales

MCQs


1. What is Data Visualization?
A. Storing data
B. Processing data
C. Representing data in graphical form
D. Deleting data

2. What is the main purpose of data visualization?
A. Increase storage
B. Improve coding
C. Easy understanding of data
D. Delete duplicates

3. Which chart is best for comparing categories?
A. Line chart
B. Pie chart
C. Bar chart
D. Scatter plot

4. Which chart is best for showing trends over time?
A. Bar chart
B. Line chart
C. Pie chart
D. Table

5. Which chart is used for percentage distribution?
A. Line chart
B. Bar chart
C. Pie chart
D. Histogram

6. A dashboard is:
A. A database
B. A programming tool
C. Collection of multiple charts
D. A file format

7. Which tool is widely used for visualization?
A. Java
B. Excel
C. Tableau
D. Linux


8. Which Microsoft tool is used for data visualization?
A. Word
B. Excel
C. Power BI
D. Outlook


9. Which tool is open-source for visualization?
A. Tableau
B. Power BI
C. Apache Superset
D. Excel


10. Which chart is best for showing sales growth monthly?
A. Pie chart
B. Line chart
C. Bar chart
D. Area chart

11. What is a slicer in Power BI?
A. Chart type
B. Filter tool
C. Database
D. API

12. Which file format is commonly used to import data?
A. .exe
B. .csv
C. .mp4
D. .dll

13. What does a bar chart represent?
A. Trend
B. Comparison
C. Percentage
D. Code

14. What does a line chart represent?
A. Comparison
B. Trend over time
C. Distribution
D. Storage

15. What does a pie chart represent?
A. Trend
B. Comparison
C. Percentage/Proportion
D. Database

16. Which tool is best for enterprise reporting?
A. Tableau
B. Power BI
C. Notepad
D. Paint

17. Which visualization tool is best for open-source environments?
A. Tableau
B. Power BI
C. Superset
D. Excel

18. What is the role of dashboards in business?
A. Coding
B. Monitoring performance
C. Data deletion
D. Backup

19. Which chart is NOT suitable for trend analysis?

A. Line chart
B. Bar chart
C. Pie chart
D. Area chart

20. What is the first step in visualization?

A. Delete data
B. Import data
C. Train model
D. Deploy system




1. What is Data Visualization?

Answer:
Data Visualization is the process of representing data in graphical formats like charts and dashboards to make it easy to understand and analyze.

2. Why is Data Visualization important?

Answer:

Simplifies complex data
Helps in quick decision-making
Identifies trends and patterns
Improves communication
3. What is a Dashboard?

Answer:
A dashboard is a collection of multiple visualizations (charts, graphs, KPIs) displayed in a single view for monitoring performance.

4. Difference between Bar Chart and Line Chart?

Answer:

Bar Chart → Used for comparison between categories
Line Chart → Used to show trends over time
5. When should you use a Pie Chart?

Answer:
Use a pie chart when you want to show percentage or proportion of parts out of a whole.

6. What is the role of data visualization in business?

Answer:
It helps businesses:

Analyze performance
Track KPIs
Make data-driven decisions
7. What is Microsoft Power BI?

Answer:
Power BI is a business analytics tool by Microsoft used to create interactive dashboards and reports from various data sources.

8. What is Tableau?

Answer:
Tableau is a powerful data visualization tool known for its drag-and-drop interface and advanced dashboard capabilities.

9. What is Apache Superset?

Answer:
Apache Superset is an open-source data visualization platform used to create dashboards and explore big data.

10. What is a Slicer in Power BI?

Answer:
A slicer is a filter used in Power BI dashboards to dynamically filter data and update visuals.