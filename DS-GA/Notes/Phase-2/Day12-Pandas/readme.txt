Pandas Introduction

Learning Objectives,
    Understand what Pandas is and why it is Understand
    Learn about Series and DataFrame
    Load data from a CSV file
    Explore data using
        head()
        tail()
        describe()
    Perform basic data analysis tasks


In the previous session, we learned NumPy, which is used for numerical operations.

Now, we will move to one of the most important libraries in DS - Pandas.

In real-world projects, data is usually stored in:
    Excel files
    CSV files
    Databases

    We need a tool to read, analyze, and manipulate this data easily

    That tool is Pandas

    Pandas is widely used by companies for handling structured data.
    So today we will learn:
        Series
        DataFrame
        Loading CSV files
        Basic data analysis

    What is Pandas ?
        Pandas is a Python library used for:
            Data analysis
            Data manipulation
            Handling structured data

        It works mainly with tables (rows and columns)


Create a project folder: code
Open terminal: ctr + ~  [ press ctr key and ~ together ]
Install virtual environment: python -m venv venv   
Activate virtual environment:   .\venv\Scripts\activate

Note:
    MEANING OF THIS is VENV is Activated 
    (venv) PS C:\


Inside project root directory [ code folder ]
create a file example.py


1] Series:
        A Series is a one-dimensional array-like structure


        Copy the code: 

            import pandas as pd
            data = [10,20,30,40,50]

            s = pd.Series(data)
            print(s)

        and RUN:
            python example.py

            Example:
                (venv) PS C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day12-Pandas\code> python example.py
                Traceback (most recent call last):
                File "C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day12-Pandas\code\example.py", line 1, in <module>
                    import pandas as pd
                ModuleNotFoundError: No module named 'pandas'


            Note: Pandas is not installed so, 
            install pandas library.
                python -m pip install pandas
                    OR
                pip install pandas

                Example: 
                    (venv) PS C:\vat\code> python -m pip install pandas
                



            Run Again Program:
                python example.py


                Output:
                    (venv) PS C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day12-Pandas\code> python example.py
                    0    10
                    1    20
                    2    30
                    3    40
                    4    50
                    dtype: int64

            Series is like a single column of data.    

2] DataFrame
    A DataFrame is a 2-dimensional table (rows and columns)

    import pandas as pd

    data = {
        "Name":["Rahul","Amit","Sneha"],
        "Marks":[85, 90, 78]
    }            

    df = pd.DataFrame(data)
    print(df)

    RUN and Check Output
        (venv) PS C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day12-Pandas\code> python .\mypandas.py
        Name  Marks
        0  Rahul     85
        1   Amit     90
        2  Sneha     78


    DataFrame is similar to an Excel sheet




Hands-On-Practical
    Now we will work with real data using Pandas

    Step 1 - Open VSCode, Create project folder, Open Terminal,
             Install VENV, Activate VENV, Install pandas

    Step 2 - Create CSV file
        students.csv
        Name,Marks,Age
        Rahul,85,20
        Amit,90,21
        Sneha,78,19
        Riya,88,20

    Step 3 - Create Python File
        pandas_demo.py

        import pandas as pd

        df = pd.read_csv("students.csv")
        print(df)

    Output:
        (venv) PS C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day12-Pandas\code> python pandas_demo.py
            Name  Marks  Age
        0  Rahul     85   20
        1   Amit     90   21
        2  Sneha     78   19
        3   Riya     88   20


    Note: This loads data from CSV into a DataFrame


    Practical 2 - head() and tail()
        pandas_demo2.py
        import pandas as pd

        df = pd.read_csv("students.csv")
        print(df)

        print("First 5 : head()")
        print( df.head() )   # first 5

        print("Last 5 : tail()")
        print(df.tail() )    # last 5

        Output:
            First 5 : head()
                Name  Marks  Age
            0  Rahul     85   20
            1   Amit     90   21
            2  Sneha     78   19
            3   Riya     88   20
            4   John     90   21
            Last 5 : tail()
                Name  Marks  Age
            3   Riya     88   20
            4   John     90   21
            5   Kate     89   22
            6  Smita     93   24
            7  Priya     90   21


    Practical 3 - describe()
        print( df.describe() )

        this gives statistical summary like:
            mean
            min
            max
            standard deviation

        Run the program and Output:

                   Marks        Age
            count   8.000000   8.000000
            mean   87.875000  21.000000
            std     4.580627   1.511858
            min    78.000000  19.000000
            25%    87.250000  20.000000
            50%    89.500000  21.000000
            75%    90.000000  21.250000
            max    93.000000  24.000000

Pandas is used in:

    • Data cleaning
    • Data analysis
    • Reporting
    • Machine learning preprocessing            