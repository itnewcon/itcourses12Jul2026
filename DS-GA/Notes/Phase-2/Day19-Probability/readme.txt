Probability and Hypothesis Testing
    Probability basics
    Normal distribution
    Hypothesis Testing

Learning Objectives
    Understand Probability basics
    Learn Normal Distribution (Bell Curve)
    Understand Hypothesis Testing (H0 & H1)
    Perform a simple A/B Testing experiment
    Apply statistics in decision making.

    In the previous session, we learned Statistics basics like mean and standard deviation.
    Now we learn Probability and Hypothesis Testing.

    These concepts help us answer questions like:
        • Is a new feature better than the old one?
        • Did marketing campaign improve sales?
        • Is this result real or just by chance?

Probability Basics
    Probability means the chance of an event happening.
        Probability = Favorable outcomes / Total outcomes

    Example
        Coin toss:
            Head = 1/2 = 0.5
            Tail = 1/2 = 0.5

        Explain:
            “Probability ranges between 0 and 1."

    Normal Distribution
        Normal Distribution is a bell-shaped curve.
        Most values are near the mean
        Few values are far from the mean.

    Mean = Median = Mode
    Symmetrical Distribution            

    Student marks often follow a normal distribution.

Hypothesis Testing
    Hypothesis testing helps us make decisions using data

    Null Hypothesis (H₀)
        No effect / no difference
    
    Alternative Hypothesis (H₁)
        There is an effect / difference

    Example:
        H₀: New website design does NOT improve sales
        H₁: New website design improves sales

    p-value:
        if p-value < 0.05 -> REJECT H0
        if p-value > 0.05 -> Accept H0


Hands-on Practical
    Now we will perform a simple A/B testing example
    Website Version A vs Versin B

    Create File
        ab_testing.py


    Code:
        import numpy as np
        from scipy import stats

        # Sample data (conversion rates)
        A = np.array([20, 22, 19, 24, 20])  # Old version
        B = np.array([28, 30, 27, 29, 31])  # New version

        t_stat, p_value = stats.ttest_ind(A,B)

        print("T-Statistics:",t_stat)
        print("P-Value:",p_value)

        if p_value < 0.05:
            print("Reject Null Hypothesis - New version is better")
        else:
            print("Accept Null Hypothesis - No significant difference")
        

    Output:
        If p-value is small → strong evidence
        If p-value is large → weak evidence

Real-World Use
    A/B testing is used in:
        • Website design
        • Marketing campaigns
        • Product features
        • UI/UX improvements