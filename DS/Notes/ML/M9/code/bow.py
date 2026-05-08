from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd

# -----------------------------------
# Sample documents
# -----------------------------------
documents = [
    "The food was good and the service was good",
    "The food was terrible"
]

# -----------------------------------
# Create Bag of Words model
# -----------------------------------
vectorizer = CountVectorizer()

# Learn vocabulary and transform documents
bow_matrix = vectorizer.fit_transform(documents)

# -----------------------------------
# Convert to readable DataFrame
# -----------------------------------
df_bow = pd.DataFrame(
    bow_matrix.toarray(),
    columns=vectorizer.get_feature_names_out()
)

# -----------------------------------
# Display results
# -----------------------------------
print("Vocabulary:\n", vectorizer.get_feature_names_out())
print("\nBag of Words Matrix:\n")
print(df_bow)