import pandas as pd

data = {
    "Student": ["Amit","Neha","Rahul","Priay","Karan"],
    "StudyHours":[2,5,3,6,4],
    "Marks":[50, 80, 60, 90, 70]
}

df = pd.DataFrame(data)
print(df)

print("Average Marks:", df["Marks"].mean())
print("Maximum Marks:", df["Marks"].max())


print(df[df["StudyHours"] > 4])




