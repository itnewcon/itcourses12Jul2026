import pandas as pd

# Create project folder
# open terminal and navigate to project folder
# python -m venv venv
#  .\venv\Scripts\activate
#  pip install pandas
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