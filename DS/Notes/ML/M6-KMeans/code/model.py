import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = {
        'AnnualIncome':[15,16, 17, 18, 19, 30, 35, 40, 45, 50 ],
        'SpendingScore':[39, 81, 6, 77, 40, 60, 65, 70, 20, 90 ]
}       

df = pd.DataFrame(data)
print(df)

kmeans = KMeans(n_clusters=3, random_state=42)

# create 3 groups

kmeans.fit(df)

df['Cluster'] = kmeans.labels_
print(df)

# c=df['Cluster'] ? colors points based on their cluster number
plt.scatter(df['AnnualIncome'], df['SpendingScore'], c=df['Cluster'])
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation using K-Means")
plt.show()

# different colors = different clusters