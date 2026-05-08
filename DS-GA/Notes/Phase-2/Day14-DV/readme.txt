Data Visualization (Matplotlib and Seaborn)
    Learning Objectives 
        Understand Data Visualization and its importance
        Learn Matplotlib basics
        Learn Seaborn basics
        Create different types of charts:
            Line Chart
            Bar Chart
            Histogram
            Scatter Plot
        
        Visualize real-world datasets

    In the previous session, we cleaned the data.

    Now the next step in DS is to visualize the data.

    Why is Visualization important ?
        Because humans Understand graphs much faster than raw data.

        Instead of reading 100 rows of data,
        a simple graph can give insights in seconds

        This is why companies like mncs, use data Visualization for decision making.

        We will learn:
            Matplotlib
            Seaborn

    
    What is Data Visualization
        Data Visualization means representing data in graphical format.

        Charts
        Graphs
        Plots

    Matplotlib
        Matplotlib is a basic plotting library in Python
        Install: pip install matplotlib

    Seaborn:
        Seaborn is built on top of Matplotlib and provides better-looking charts.

        pip install seaborn

Hands-on:
    Now we will create charts step by step:


Step 1: Create Python File
    visualization.py

    p1: Line Chart

    import matplotlib.pyplot as plt

    x = [1, 2, 3, 4, 5]
    y = [10, 20, 25, 30]

    plt.plot(x,y)
    plt.title("Line Chart")
    plt.xlabel("X Axis")
    plt.ylabel("Y Axis")

    plt.show()

    Line chart shows trends over time.

    P2: Bar Chart
        import matplotlib.pyplot as plt
        names = ["Rahul", "John", "Peter"]
        marks = [80, 90, 70]

        plt.bar(names, marks)
        plt.title("Student Marks")

        plt.show()

        Bar chart compares categories   

    P3: Histogram
        import matplotlib as plt
        data= [10, 20, 20, 30, 30, 30, 40 ]

        plt.hist(data)
        plt.title("Histogram")

        plt.show()

        Histogram shows data distribution

    P4: Scatter Plot
        import matplotlib.pyplot as plt

        x = [1,2,3,4]
        y = [10, 15, 25, 30]

        plt.scatter(x, y)

        plt.title("Scatter Plot")

        plt.show()

        Scatter Plot show relationships between variables

P5: Seaborn Chart
    import seaborn as sns
    import pandas as pd
    import matplotlib.pyplot as plt

    data = {
        "Name":[ "John", "Peter", "Rahul"],
        "Marks": [80, 90, 60]
    }

    df = pd.DataFrame(data)

    sns.barplot(x="Name",y="Marks",data=df)

    plt.show()

    Seaborn makes charts more visually appealing


Use of Visualization:
    Visualization is used in:
        • Business dashboards
        • Data analysis reports
        • Machine learning insights
        • Financial analytics

Today we learned:
    What Data Visualization is
    Matplotlibt basics
    Seaborn basics
    Created line, bar, histogram and scatter plots

    Visualization helps us Understand data quickly and effectively.
    