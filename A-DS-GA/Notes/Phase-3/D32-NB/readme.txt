Naive Bayes

Till now we learned multiple supervised ML algorithms:
    Logistic Regression
    KNN
    DT
    RF


By the end of this session,
    Understand Naive Bayes algorithm
    Learn Bayes Theorem
    Understand Conditional Probability
    Learn difference between:
        Gaussian Naive Bayes
        Multinomial Naive Bayes

    Build Spam Detection model
    Evaluate classification metrics
    Compare Naive Bayes with Logistic Regression

We learned:
     Logistic Regression
     KNN
     Decision Trees
     Random Forest
     SVM

     Today we learn one of the fastest and simplest classification algorithms:
     Naive Bayes

    Naive Bayes is heavily used in:
        Spam Detection
        Email Filtering
        Text classification
        Sentiment analysis

Nave Bayes:
    Very fast
    Works amazingly for text data
    Requires less training data
    performs well even on huge datasets


Example:
    A person carries an umbrella
    we cant say directly it is raining.
    We are predicting based on probability.
    that is the foundation of nave bayes.



What is Naive Bayes?
    Naive Bayes is a probability-based Machine Learning algorithm

    it predicts output using probabilities.
    Example:
        is email spam or not spam?
        is review +ve or -ve ?
        is transaction fraud or genuine ?

        NB calculates "Given these features, what is the probability this belongs to a class



    It predicts based on:
        Probability of occurrence


    Bayes Theorem:
        P(A|B) = [P(B|A) × P(A)] / P(B)

        Probability of A happening after seeing B
        What is the probability student PASSES if student solved 10 questions
        A  Student Passes
        B  Student solved 10 questions

        P(A) - Probability student passes
            60% students pass

            P(Pass) = 0.6

        P(B|A) - If student passed, what is probability they solve questions

            P(10Q| Pass) - 80%
            
        P(B) - Overall probability students solved 10 questions
            50% students solved 10 questions

            P(10Q) = 0.5

        P(A|B) - This is FInal Answer

            If student solved 10 Questions
            what is probability student passes?

            P(Pass |  10Q)  =  P( 10Q | Pass )  * P(Pass)   /  P (10Q)

                        =   Std passed solving 10 Q  * Std passed  / Std solved 10 Q

            Old belief  + New Evidence
            Student may pass  +  Student solved 10 Questions, practiced regularly

            now teacher confidence increases
            this confidence updates bayes theorem




    Problem Statement
        1% people have disease
        test correctly detects disease 95% times
        false positive rate 5%

        If test is positive, what is actual chance person has disease ?

        Define events
            A = Person has disease
            B = Test Positive


        Values
            P(A) = 0.01  
            only 1 % population has disease
                    TP-Sick * 1% disease  +   FP-Healthy * 0.99
            P(B) = (0.95 * 0.01) + (0.05*0.99)
                 = 0.059

            P(B|A) = 0.95
            Final Bayes 
                P(A|B) = [P(B|A) × P(A)] / P(B)
                       = 16 %

            Even after testing positive, probability is only 16%
            why ?
                Disease rare
                false positive large

            This is why probability matters in AI


        if person has disease(A) exist, test catches it 95% times
        P(B|A) = 0.95

        Calculate Overall Positive Probability
            Positive Result can happen TWO Ways

            True positive - Person is sick and test correctly says sick
            False positive - Model predicted sick but person is healthy




        P(A)  probability of A happening
        P(B)  probability of B happening
        P(B|A)  probability of B when A already happened
        P(A|B)  probability of A given B


If clouds are present, what is probability of rain ?
this is called conditional probability


Conditional Probability
    Probability of event happening under some condition.
    
    Example:

    Probability of rain given clouds
    Probability of disease given symptoms
    Probability of spam given certain words


Gmail -> Spam filtering
Banking -> Fraud detection
Netflix -> Recommendation
Healthcare -> Disease prediction
Cybersecurity -> Inrusion Detection



Why Called “Naive”?
    NB assumes: Features are independent
    in spam detection:
        Words: free, offer, money
        NB assumes: each word independently contributes to spam probability

        if message contains: WIN, FREE, money
        Spam or Ham ?

        Naive Bayes mathematically calculates this.


    Even though real-world features may not actually be independent

Types of Naive Bayes
    Gaussian Naive Bayes
        Used for: Continuous numerical data
        Example:
            Height
            Weight
            Age
            Salary

        

    Multinomial Naive Bayes
        Used for:
            Text data
            Word counts

            Word frequencies
            Number of Occurrences
            NLP tasks

        Example:
            Spam Detection
            NLP tasks

    Gaussian vs Multinomial
    Feature	    Gaussian NB	            Multinomial NB
    Data Type	Continuous	            Text/Count
    Example	    Age, Salary	            Word Frequency   
    use         Numerical Prediction    NLP/Text Classification

    Which NB type should we use for email spam filtering ?
    Multinomial NB



Disease Test
    1% of people have a disease
    A test detects disease correctly 95% of the time
    But it also gives false positive 5% of the time

    If a person tested positive, what is the chance they actually have the disease? 


Step 1: Define Events
    A = Person has disease
    B = Test is positive

Step 2: Values
    Probability person has disease
        P(A)=0.01

    (1%)

    Probability test is positive if disease exists
        P(B∣A)=0.95
        (95%)

Probability of positive test overall

    This includes:
        true positives
        false positives
        
        P(B)=(0.95×0.01)+(0.05×0.99)
        P(B)=0.0095+0.0495=0.059

Step 3: Apply Bayes Theorem
    P(A∣B)= 0.95×0.01
             0.059
    
        
    P(A∣B)=0.161
    ≈ 16.1%        

    Even after testing positive, the person has only about 16% chance of actually 
    having the disease.    

    Why?

    Because:
        Disease is very rare
        False positives are relatively common    

    Bayes Theorem is used in:
        Medical diagnosis
        Spam email filtering
        Fraud detection
        AI/ML prediction systems
        Recommendation engines
        Cybersecurity alerts        



import pandas as pd  # Data Handling

from sklearn.feature_extraction.text import CountVectorizer  # Convert text into numbers
from sklearn.model_selection import train_test_split 
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

data = {
    "Message": [
        "Win money now",
        "Hello friend",
        "Claim your free prize",
        "Meeting at 5 PM",
        "Limited offer buy now",
        "Project discussion tomorrow"
    ],

    "Label": [
        "Spam",
        "Ham",
        "Spam",
        "Ham",
        "Spam",
        "Ham"
    ]
}

df = pd.DataFrame(data)
print(df)

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(df["Message"])
y = df["Label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = MultinomialNB()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
print("\nAccuracy:", accuracy)

print("\nConfusion Matrix:\n")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:\n")
print(classification_report(y_test, predictions))




Did model classify correctly?
Why is Naive Bayes fast?


Naive Bayes is probability-based
Works very well for text classification
Assumes feature independence

Naive Bayes is used in:
    • Spam filtering
    • Sentiment analysis
    • News categorization
    • Recommendation systems

Compare with Previous Algorithm
                        Text ?
    KNN     Slow        No
    DT      Medium      Moderate 
    RF      Slower      Moderate
    SVM     heavy       Good
    LogR    Good        Good
    NB      Very fast   Excellent

if company has:
    millions of emails
    huge text datasets
    fast prediction requirement

    NB becomes excellent coice


We learned:
    Probability Concepts
    Conditional probability
    Bayes Theorem
    Why NB called Naive
    Gaussian vs M NB
    Spam detection project
    classification metrics
    Compare with different models
    