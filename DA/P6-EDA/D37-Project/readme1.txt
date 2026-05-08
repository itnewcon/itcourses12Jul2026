Capstone Project 2 – HR Employee Attrition Analysis
Project Title
    Employee Attrition Analytics & Retention Insights

    In many companies, employee turnover is a major problem.
    When employees leave the organization, companies lose productivity and incur hiring costs.

    Data Analytics helps HR departments identify patterns and reasons behind employee attrition.
    In this project, we will analyze employee data and identify factors affecting employee retention.

Learning Objectives
    You will learn to:
        Analyze HR datasets
        Identify attrition patterns
        Perform data analysis using Python
        Create dashboards in Power BI
        Provide business recommendations

Dataset
    Create this dataset:

    employee_attrition.csv

    EmployeeID,Department,Age,Salary,Experience,Attrition
    101,Sales,25,30000,2,Yes
    102,IT,30,50000,5,No
    103,HR,28,35000,3,No
    104,Sales,35,45000,7,Yes
    105,IT,40,70000,10,No
    106,HR,32,42000,6,No
    107,Sales,27,32000,3,Yes
    108,IT,38,65000,9,No
    109,Sales,29,34000,4,Yes
    110,HR,33,41000,5,No

Business Questions

    You must answer:
        Which department has highest attrition?
        Do younger employees leave more often?
        Is salary related to attrition?
        Which experience group has highest attrition?
        What recommendations can reduce attrition?

Step 1 – Load Dataset (Python)
    import pandas as pd

    df = pd.read_csv("employee_attrition.csv")
    print(df.head())

Step 2 – Attrition Count
    attrition_count = df["Attrition"].value_counts()

    print(attrition_count)

    Example output:

    No     6
    Yes    4

    Meaning:

    4 employees left the company.

Step 3 – Attrition by Department
    dept_attrition = df.groupby("Department")["Attrition"].value_counts()

    print(dept_attrition)

    This shows which department has more employee turnover.

Step 4 – Average Salary
    avg_salary = df.groupby("Department")["Salary"].mean()
    print(avg_salary)

Step 5 – Average Experience
    avg_exp = df.groupby("Attrition")["Experience"].mean()
    print(avg_exp)

    Helps understand if less experienced employees leave more.

Step 6 – Visualization
    import matplotlib.pyplot as plt

    df["Department"].value_counts().plot(kind="bar")
    plt.title("Employees by Department")
    plt.show()

Step 7 – Attrition Visualization
    df["Attrition"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Attrition Distribution")
    plt.show()

    You visually understand attrition trends.

Step 8 – Power BI Dashboard
    You must create dashboard containing:
        KPI Cards
        Total Employees
        Total Attrition
        Attrition Rate

    Charts
    Chart	        Purpose
    Bar chart	    Attrition by department
    Pie chart	    Attrition distribution
    Column chart	Salary by department
    Table	        Employee details

Key Insights (Example Answers)
    You should identify insights like:
        Sales department has highest attrition.
        Employees with lower salary tend to leave more.
        Employees with less experience leave frequently.
        IT department has better retention.

Business Recommendations
    You must suggest solutions.

    Example:
        Increase salary for junior employees
        Improve work-life balance
        Provide career growth opportunities
        Improve training and engagement programs


Evaluation Criteria
    Criteria	            Marks
    Data Analysis	        25
    Python Implementation	25
    Dashboard	            25
    Business Insights	    25

    Total = 100 Marks

Skills Practiced

    You apply:
        YouData cleaning
        YouPandas analysis
        YouVisualization
        YouBusiness analytics thinking
        YouDashboard design