Data Cleaning with Pandas

In real companies, data is never clean.

You will not get perfect excel sheets

you will get:
    missing values
    wrong spellings
    extra spaces
    duplicates
    incorrect data types

    Today we learn how to clean messy data using Pandas

    This is 70% of a DA job

Learning Objectives
    Identify missing values
    Handle null values
    Remove duplicates
    Fix data types
    Clean text columns
    Prepare dataset for analysis

Step 1 - Create Messy Dataset
    hr_messy_data.csv
        EmployeeID,Name,Department,Salary,Experience
        101,Amit,IT,40000,2
        102,Neha,HR,,3
        103,Ravi,Finance,50000,5
        104,Sneha,IT,45000,
        105,Arjun,Sales,30000,1
        105,Arjun,Sales,30000,1
        106,Karan,it,38000,2
        107,Priya,HR ,42000,4
        108,,Finance,52000,6

    Problems in this dataset:
        Missing Salary
        Missing Experience
        Duplicate Rows
        Small/Capital mismatch (IT/it)
        Extra Space in HR
        Missing Name


Step 2 - Load Dataset
    import pandas as pd
    df = pd.read_csv("hr_messy_data.csv")

    # identify problems
    df.info()

        Check:
            Null Values
            Data Types
    
    # Check Missing Values
    df.isnull().sum()

    # Handle missing values
    # Drop missing rows
    df.dropna()



import pandas as pd

df = pd.read_csv("hr_messy_data.csv")
print(df)

# identify problems
#df.info()


# Check Missing Values
# print( df.isnull().sum() )

# Drop missing rows
#df = df.dropna()
#print(df)

# Fill Missing Values
df.fillna( {'Salary': df['Salary'].mean()}, inplace=True )
df.fillna( {'Experience': df['Experience'].mean()}, inplace=True )

# Fill Missing Name
df.fillna( {'Name': "Unknown"}, inplace=True )

# remove duplicates
df.drop_duplicates(inplace=True)

# remove extra spaces
df["Department"] = df["Department"].str.strip()

# IT/ it -> IT
df['Department'] = df['Department'].str.upper()


# check type
print("Data Types")
print(df.dtypes)

df['Experience'] = df['Experience'].astype(int)
print(df.dtypes)

# print(df)

# Check Missing Values
# Drop missing rows
df = df.dropna()
print(df.isnull().sum())

# Final Clean Dataset
print(df)

'''
Now Dataset is:
    No nulls
    No duplicates
    Consistent text
    Correct types
    
Give average salary by department    
    If data not cleaned:
        Wrong averages
        Duplicate counting
        Wrong reporting

    Bad cleaning = Wrong decision
    
'''

Summary
    cleaning data is more important than fancy dashboards
    without clean data - wrong insights

We will start Data analysis using Cleaned Data

