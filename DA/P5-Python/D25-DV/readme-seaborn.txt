Seaborn and EDA (Exploratory Data Analysis)

Learning Objectives
    Understand what EDA (Exploratory Data Analysis) is
    Learn correlation between variables
    Create heatmaps using seaborn
    Create pairplots for multi-variable analysis
    perform basic EDA on a dataset
    Generate insights from data visually

So far we have learned:
    • NumPy for numerical data
    • Pandas for data handling
    • Matplotlib & Seaborn for visualization    

Exploratory Data Analysis EDA
    EDA means:
        Understanding the data
        Finding patterns
        Detecting relationships
        Identifying anomalies

    Before building any ML model, we must first analyze and understand the data.

    Many companies perform EDA before making decisions

What is Correlation ?
    Correlation tells us how two variables are related.
    Values range from:
        +1 -> Strong +ve relation
        0  -> No relation
        -1 -> Strong negative relation

    Example:
        Study hours vs Marks -> Positive correlation
        Price vs Demand -> Negative Correlation

Heatmap
    A heatmap is used to visualize correlation.
    A heatmap chart showing relationships between columns in your dataset
    it uses colors to represent values.

        import seaborn as sns    # creating statistical charts
        import pandas as pd      # read, process and analyze data
        import matplotlib.pyplot as plt   # basic plotting

        df = pd.read_csv("students.csv")   # reads csv file and converts to DF
        corr = df.select_dtypes(include='number').corr() 
                                            # compute: correlation matrix
                                                |       | Marks | Age |
                                                | ----- | ----- | --- |
                                                | Marks | 1.0   | 0.5 |
                                                | Age   | 0.5   | 1.0 |

                                        # +1 : +ve relation   0:no relation  -1: -ve relation
        sns.heatmap(corr, annot=True)   # Draws heatmap color-based table
                                        # annot shows numbers inside boxes
        plt.show()          # displays the graph


    Summary:
        Load data
        Calculate relationships
        Visualize using heatmap
        Show result


Pairplot
    A pairplot shows relationships between multiple variables.
        sns.pairplot(df)
        plt.show()

        This creates multiple scatter plots automatically.


Hands-on Practical
    Now we will perform EDA step by step

    Step 1 - Install Seaborn
        pip install seaborn
    
    Step 2 - Create Python File
        eda.py

    P1:
        import pandas as pd

        df = pd.read_csv("students.csv")
        print(df.head(5))

    P2: Basic Info
        print( df.info() )
        print( df.describe() )


        # 25% : 40  meaning number of students scored less than 40 are 25% of total students.
        # 50% : 60
        
    P3: Correlation Matrix
        print( corr = df.select_dtypes(include='number').corr()  )

    P4: Heatmap
        import seaborn as sns
        import matplotlib.pyplot as plt

        sns.heatmap(df.corr(), annot=True, cmap="coolwarm")

        plt.title("Correlation Heatmap")
        plt.show() 

    P5: Pairplot
        sns.pairplot(df)
        plt.show()
    
    P6: distribution plot
        sns.histplot(df["Marks"])
        plt.show()

Insights:
    • Which feature affects marks the most?
    • Are there any patterns?
    • Are there any outliers?    

    This is the main goal of EDA.

Use of EDA:
    EDA is used in:
        • Machine learning model preparation
        • Business decision-making
        • Financial forecasting
        • Customer behavior analysis    

    Use EDA to understand user behavior and trends.        