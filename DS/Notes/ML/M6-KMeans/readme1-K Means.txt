K-Means Clustering


    It automatically groups similar data points together.

    you own an e-commerce company
    thousands of customers visit your website every month.

    Some customers:
        Spend very little
        Some spend moderately
        Some are premium buyers

        But theres a challenge: no labels exist
        You don't know who belongs to which category.
        You need a way to automatically identify customer groups.        

Learning Objectives
    Understand what clustering is
    Explain unsupervised learning
    What K-Means algorithm is and what it does
    Where K-Means is used in real-life
    Implement K-Means model using Python
    Visualize customer segments
    Interpret clustering results

e-commerce website, thousands of customers visit,
    who is average spender
    who is premium customer
    who is budget buyer

    No label's are given

    You want to group similar customers together automatically

    This is where K-Means clustering is used.


Topic Introduction
    ML has 2 major types:
        Supervised Learning
            Data has labels
            Spam or Not Spam

        Unsupervised learning
            Data has no labels
            Model discovers hidden patterns

        K-Mean belongs to Unsupervised Learning


What is Clustering ?
    Clustering means :
        Grouping similar data points together.

    Example:
        Similar customers
        Similar products
        Similar documents

    Think of organizing books by category in a library

What is K-Means?
    K-Means is an unsupervised learning algorithm that groups similar data points together.
    K-Means is an algorithm that divides data into K groups

    No output column
    No pass/fail
    Model finds patterns by itself

    K -> Number of groups/ clusters
    Cluster -> Group of similar data/ points
    Centroid -> Center of a cluster
    Iteration -> Repeating steps until stable

    Choose number of clusters (K)
    Randomly place K centroids
    Assign each point to nearest centroid
    Move centroids to center
    Repeat until centroids don't move


 Group Customers based on Annual Income, Spending Score

    K : Number of groups we want
    Example:
        Budget Customers
        Regular Customers
        Premium Customers
    
    K = 3


How K-Means Works
    1. Choose K
    2. randomly place K centroids
    3. Assign each point to nearest centroid
    4. Move centroids to cluster center
    5. Repeat until centroids stop moving


Imagine placing 3 magnets on table full of iron nails

Each nail moves toward the nearest magnet

Eventually, natural groups form.

That's K-Means


Real World Applications
    Customer Segmentation
    Market Basket Analysis
    Image Compression
    Fraud Detection
    Social Network Analysis
    Recommendation Systems

Problem Statement
    We want to group customers based on:
        Annual Income
        Spending Score

    Goal:
        Identify customer segments automatically


Step 1: Create a project folder and Open in VSCode

Step 2: Navigate to project in terminal

Step 3: Install VENV
        python -m venv venv
        venv/Scripts/activate
    
Step 4: Install Required Libraries
        pip install pandas matplotlib scikit-learn




Step 5: Import Libraries
    import pandas as pd
    import matplotlib.pyplot as plt
    from sklearn.cluster import KMeans


    # Create Dataset
    data = {
        'AnnualIncome':[15,16, 17, 18, 19, 30, 35, 40, 45, 50 ],
        'SpendingScore':[39, 81, 6, 77, 40, 60, 65, 70, 20, 90 ]
    }       

    # Convert to DataFrame
    # df = pd.read_csv("abc.csv")

    df = pd.DataFrame(data)
    print(df)

    '''
    Expected Output
                    AnnualIncome  SpendingScore
            0            15             39
            1            16             81
            2            17              6
            3            18             77
            4            19             40
            5            30             60
            6            35             65
            7            40             70
            8            45             20
            9            50             90

    '''

    # Create K-Means Model
    # n_clusters = 3 ? create 3 customer groups
    # random_state=42 ? reproducible results

    kmeans = KMeans(n_clusters=3, random_state=42)

    # create 3 groups


    # Train the Model
    kmeans.fit(df)

    '''
        What happens Internally ?
            Random cenroids are placed
            Customers assigned to nearest centroid
            Centroids updated
            Process repeats until stable
    '''

    df['Cluster'] = kmeans.labels_
    print(df)

    '''
                AnnualIncome  SpendingScore  Cluster
        0            15             39        2
        1            16             81        1
        2            17              6        0
    '''


    # Step : Visualize Clusters
    # c=df['Cluster'] ? colors points based on their cluster number
    plt.scatter(df['AnnualIncome'], df['SpendingScore'], c=df['Cluster'])
    plt.xlabel("Annual Income")
    plt.ylabel("Spending Score")
    plt.title("Customer Segmentation using K-Means")
    plt.show()

    # different colors = different clusters
    # Each dot represents one customer
    # Similar customers appear together


Note:
    Possible customer groups:
        Cluster 0
            Low spending customers
        
        Cluster 1
            Premium customers

        Cluster 2
            Average customers
        
        