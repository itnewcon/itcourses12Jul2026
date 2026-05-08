Introduction to Machine Learning

Learning Objectives
    Before we begin today’s session, let us understand what we will learn.

    By the end of this session, you will be able to:
        Understand what Machine Learning is
        Learn different types of ML
        Understand ML workflow
        Learn Overfitting vs Underfitting
        Understand Bias-Variance Tradeoff
        Build first ML model using Linear Regression

Topic Introduction
    Till now we have:
        • Learned Python
        • Worked with data using Pandas
        • Cleaned and visualized data
        • Applied statistics and probability

    Now we move to the most exciting part: Machine Learning

    Machine Learning allows computers to:
        Learn from data [ data has to be clean ]
        Make predictions [ it will learn the pattern and predicts ]
        Improve automatically

    Companies use ML for:
        • Recommendations  [ amazon - Recommendation Section ]
        • Predictions  [ what would be the sales this summer ]
        • Automation  [ developers develops the code, push the code to github, builds, executed automatically ]

What is Machine Learning?
    Machine Learning is a method where machines learn from data without being 
    explicitly programmed.

    Example
        • Predict house prices  [ collect data in your city, input area sq. ft ]
        • Recommend movies  [ netflix - people also watched ]
        • Detect spam emails [ based on what email - won the lottery, jackpot ]

Types of Machine Learning
    1. Supervised Learning
        Data is labeled (input + output)
            model.fit(provide thousands of cat and dog picture)
                [ show the picture of the cat, that has labelled "CAT" ]
                [ show the picture of the dog, that has labelled "DOG" ]

            model.predict(show the new picture to students)
                [ next time teacher shows students picture of cat, without labelled 
                asked students to predict it ? ]

            Examples:
            • Predict marks [ ask model to predict marks when i studied 
                                8 hours per day, attendance is 80 
                                my marks ? 90 marks
                                ]
            • Predict salary [ what is my work experience, and my age, post ]

    2. Unsupervised Learning
        Data has no labels - machine doesn't know the labels e.g. cat image or dog image

        you are training model with images of cat, dog, and elephant

        imagine you went to party
        once you entered the hall, there's buffey
        
        100 apple - class 1
        50 pineapple - class 2
        30 guava - class 3

        model.predict(provided image for guava)   // this class 3 => Guava
        Examples:
            • Customer segmentation  [ rich customer, average, poor ]
            • Clustering

    3. Reinforcement Learning
        Learning through reward and punishment
        Examples:
            • Self-driving cars
            • Game AI        

ML Workflow
        Collect Data
        Clean Data
        Analyze Data (EDA)
        Split Data (Train/Test)  [ Total question 100 ] 
            [ your teacher gives you 80 questions to practice ] 
            [ 20 questions keeps for the test ] => 90% accuracy [ good progress ]
                                                   40% accuracy [ not good ]
        
        Train Model
        Evaluate Model
        Improve Model

Overfitting vs Underfitting
    Overfitting
        Model learns too much (including noise)
        High accuracy on training
        Poor performance on new data

    Underfitting - 100 questions you are supposed to learn, but you learned 10 questions
        Model learns too little
        Poor performance everywhere

Bias-Variance Tradeoff
    Bias = Error due to assumptions   [ in a company, 50% data for men, 50% data for women
                                        company hired 80% mens employee ]
                                    [ model is trained for such data, there is less chance for the woment to get hired ]
    Variance = Error due to sensitivity

    Goal: Balance both

Today we learned:
    What is Machine Learning
    Types of ML
    ML workflow
    Overfitting vs Underfitting
    Bias-Variance Tradeoff
    Built first ML model    