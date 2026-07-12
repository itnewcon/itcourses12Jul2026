Feature Engineering

Learning Objectives
    Understand Feature Engineering
    Learn why preprocessing is important
    Apply Feature Scaling
    Use:
        StandardScaler
        MinMaxScaler
    Encode categorical variables
    Understand:
        Label Encoding
        One-Hot Encoding
    Build complete preprocessing pipeline
    Prepare datasets for Machine Learning models

Till now we have learned many ML models
Real world data is messy
Problems include:
    Missing values
    Different scales
    Text categories
    Duplicate records

   Age	Salary
    20	20,000
    40	2,00,000

    Salary values are much larger than age values.
    This can confuse Machine Learning algorithms.          

    So before training models, we must preprocess data.

    This process is called: Feature Engineering

What is Feature Engineering?    
    Preparing and transforming data into better format for Machine Learning.

    Improve model performance
    Improve accuracy
    Reduce noise

What is Feature Scaling?
    Feature Scaling brings values into similar range.        
    Before scaling:
        Age	Salary
        25	500000

Types of Scaling
    StandardScaler
        Formula:
        z = (x - mean) / standard deviation        

        Mean becomes 0
        Standard deviation becomes 1
        Normally distributed data


    MinMaxScaler
        Formula:
            (x - min) / (max - min)

        Converts values between:
            0 and 1
            Best for:
                Neural Networks
                Deep Learning

    Encoding Categorical Variables
        Machine Learning models cannot understand text directly. 
        Male  -> 1
        Female -> 0

        Need conversion into numbers

    Label Encoding
        Converts categories into numbers.
        Example:
            Gender	Encoded
            Male	0
            Female	1

    One-Hot Encoding

        Creates separate columns.

        Example:

        Gender_Male	    Gender_Female
        1	            0
        0	            1            

    Important Concept
        One-Hot Encoding avoids false ordering.        





Hands-On Practical 1 – Feature Scaling

feature_scaling.py
    import pandas as pd

    from sklearn.preprocessing import (
        StandardScaler,
        MinMaxScaler
    )

    data = {
        "Age": [20, 25, 30, 35, 40],
        "Salary": [20000, 30000, 40000, 50000, 60000]
    }

    df = pd.DataFrame(data)

    print("Original Dataset:\n")
    print(df)

    standard_scaler = StandardScaler()

    scaled_standard = standard_scaler.fit_transform(df)
    print("\nStandard Scaled Data:\n")
    print(scaled_standard)
    # StandardScaler creates negative and positive values

    minmax_scaler = MinMaxScaler()
    scaled_minmax = minmax_scaler.fit_transform(df) 
    print("\nMinMax Scaled Data:\n")
    print(scaled_minmax)
    # MinMaxScaler creates values between 0 and 1


Hands-On Practical 2 – Label Encoding
    import pandas as pd

    from sklearn.preprocessing import LabelEncoder

    data = {
        "Gender": ["Male", "Female", "Female", "Male"]
    }

    df = pd.DataFrame(data)
    print("Original Dataset:\n")
    print(df)

    # Label Encoding
    encoder = LabelEncoder()

    df["Gender_Encoded"] = encoder.fit_transform(
        df["Gender"]
    )

    print("\nEncoded Dataset:\n")
    print(df)




Hands-On Practical 3 – One-Hot Encoding
    import pandas as pd

    data = {
        "City": ["Mumbai", "Pune", "Nashik", "Mumbai"]
    }

    df = pd.DataFrame(data)

    print("Original Dataset:\n")
    print(df)

    encoded = pd.get_dummies(df)

    print("\nOne-Hot Encoded Dataset:\n")
    print(encoded)




import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression


data = {
    "Age": [20,25,30,35,40],
    "Salary": [20000,30000,40000,50000,60000],
    "City": ["Mumbai","Pune","Nashik","Mumbai","Pune"],
    "Purchased": [0,0,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Age", "Salary", "City"]]
y = df["Purchased"]

numeric_features = ["Age", "Salary"]
categorical_features = ["City"]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "num",
            StandardScaler(),
            numeric_features
        ),
        (
            "cat",
            OneHotEncoder(),
            categorical_features
        )
    ]
)

pipeline = Pipeline([
    ("preprocessing", preprocessor),
    ("model", LogisticRegression())
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

pipeline.fit(X_train, y_train)

predictions = pipeline.predict(X_test)
print("Predictions:")
print(predictions)