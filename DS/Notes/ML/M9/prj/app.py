# =========================================
# STEP 1 - IMPORT LIBRARIES
# =========================================

import pandas as pd

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score


# =========================================
# STEP 2 - LOAD DATASET
# =========================================

df = pd.read_csv("spam.csv")

print("\nFIRST 5 RECORDS")
print(df.head())


# =========================================
# STEP 3 - NLP TEXT CLEANING
# =========================================

# load english stopwords
stop_words = set(stopwords.words("english"))


def clean_text(text):

    # convert to lowercase
    text = text.lower()

    # tokenize words
    tokens = word_tokenize(text)

    # remove stopwords + punctuation + numbers
    filtered_words = [
        word
        for word in tokens
        if word.isalpha() and word not in stop_words
    ]

    # join words again
    return " ".join(filtered_words)


# =========================================
# STEP 4 - APPLY CLEANING
# =========================================

df["clean_text"] = df["text"].apply(clean_text)

print("\nCLEANED DATA")
print(df[["label", "clean_text"]].head())


# =========================================
# STEP 5 - CONVERT TEXT TO NUMBERS
# =========================================

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(df["clean_text"])

y = df["label"]


# =========================================
# STEP 6 - SPLIT DATASET
# =========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# =========================================
# STEP 7 - TRAIN MODEL
# =========================================

model = MultinomialNB()

model.fit(X_train, y_train)

print("\nMODEL TRAINED SUCCESSFULLY")


# =========================================
# STEP 8 - MAKE PREDICTIONS
# =========================================

predictions = model.predict(X_test)


# =========================================
# STEP 9 - CHECK ACCURACY
# =========================================

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL ACCURACY")
print(round(accuracy * 100, 2), "%")


# =========================================
# STEP 10 - TEST CUSTOM EMAILS
# =========================================

while True:

    user_email = input("\nEnter Email Text: ")

    # clean user input
    cleaned_email = clean_text(user_email)

    # convert into tfidf numbers
    email_vector = vectorizer.transform([cleaned_email])

    # prediction
    result = model.predict(email_vector)

    print("\nPREDICTION:", result[0])

    choice = input("\nDo you want to test another email? (yes/no): ")

    if choice.lower() != "yes":
        break