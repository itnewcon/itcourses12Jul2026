import csv

data = [
            ["id", "name", "salary"],
            [101, "Rahul", 50000],
            [102, "Amit", 60000]
        ]

with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)