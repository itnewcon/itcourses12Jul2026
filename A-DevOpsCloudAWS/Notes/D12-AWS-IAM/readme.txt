AWS IAM (User and Access Management)

Learning Objectives
    Understand IAM
    Understand Users, Groups, Roles, Policies
    Create IAM user
    Assign permissions
    Enable secure access to AWS

IAM is a core security service in Amazon web services

Part 1 
    What is IAM?
        IAM stands for Identity and Access Management.
        It is used to control who can access AWS resources and what actions they can perform

    In a compnay, many people work with cloud infrastructure
        DevOps engineers
        Developers
        Testers
        Security teams

    We can not give everyone full access to AWS
    So we use IAM to control permissions

    Example
    User	            Permission
    DevOps Engineer	    Full EC2 access
    Developer	        Limited deployment access
    Tester	            Read-only access

    IAM helps enforce security best practices.

IAM Core Components
    There are four important IAM components.


    IAM users:
        An IAM User represents a person or application

        Example:
            devops-user
            developer-user
            automation-script-user
        
        Each user has:
            Username
            Password or access keys
            Permissions
        
    IAM Groups
        Groups are collections of users

        Example Groups:
            Developers
            DevOps
            Admins

        Instead of assigning permissions to every user, 
        we assign permissions to group.

        Developers group → Access to S3
        All developers automatically get that permission.

    IAM Policies
        Policies define permissions
        They are written in JSON format
        Example policy:
            {
                "Effect" : "Allow",
                "Action":"S3:*",
                "Resource":"*"
            }

        Allow all S3 actions

    IAM Roles
        Roles are used when services need access to other services

        EC2 instance -> Access S3 bucket

        Instead of storing credentials in server we attach IAM Role.
    
    IAM Best Practices:
        Do NOT use root account daily
        Create IAM users
        Use least privilege principle
        Enable MFA (Multi-Factor-Authentication)

    
Hands-On Practical

Practical 1 - Open IAM Dashboard
    Login to AWS Console
    Search - IAM
    Open IAM Dashboard

Practical 2 - Create IAM User
    
    Click: Users -> Create User

    Step 1 - Enter Username
        Example: devops-user

    Step 2 - Select Acces Type
        Choose:
            AWS Management Console access
            Set password
    
    Step 3 - Set Permissions
        Choose
            Attach Policies Directly
        
        Select:
            Admistrator Access

    Step 4: Create User
        Click: Create user
        User is created successfully


Login Using IAM User
    Logout from root account
    Login again using

    Account ID
        Username: devops-user
        Password
        
        Now you are using IAM user

        This is secure practice in real companies

    
Create IAM Group
    User Groups -> Create Group
    Group Name:
        Developers
    
    Attach Policy:
        amazonS3ReadOnlyAccess

    Add users to group


Create IAM Role
    Roles are used when AWS services need permissions

    EC2 -> Access S3

    Steps:
        IAM -> Roles -> Create Role

    Select: AWS Service
    Choose: EC2

    Attach Policy:
        AmazonS3FullAccess

    Create Role:
        Now EC2 instances can use this role to access S3










1. What does NLP stand for?

A. Natural Learning Process
B. Natural Language Processing
C. Neural Language Program
D. Network Learning Process

2. NLP is a field of:

A. Database
B. Networking
C. Artificial Intelligence
D. Cyber Security

3. Which company product is a voice assistant?

A. Excel
B. Alexa
C. Chrome
D. Photoshop

4. Tokenization means:

A. Removing text
B. Breaking text into smaller pieces
C. Encrypting text
D. Translating text

5. Which of the following is a token?

A. Word
B. Sentence
C. Character
D. All of the above

6. What is the output of tokenization for:
"I love NLP"

A.

["I love NLP"]

B.

["I", "love", "NLP"]

C.

["ILoveNLP"]

D.

["love"]
7. Stopwords are:

A. Important words
B. Common words with little meaning
C. Programming keywords
D. Numbers

8. Which is a stopword?

A. Python
B. Cricket
C. the
D. NLP

9. Which library is commonly used for NLP in Python?

A. NumPy
B. TensorFlow
C. NLTK
D. Flask

10. Which function is used for word tokenization?

A.

split_word()

B.

tokenize_words()

C.

word_tokenize()

D.

word_split()
11. Which package contains stopwords in NLTK?

A.

nltk.math

B.

nltk.corpus

C.

nltk.array

D.

nltk.ai
12. What is Lemmatization?

A. Removing punctuation
B. Breaking sentences
C. Converting words to root dictionary form
D. Translating text

13. What is the lemma of:
running

A. runn
B. runner
C. run
D. runs

14. Which is more accurate?

A. Stemming
B. Lemmatization
C. Both same
D. None

15. Stemming usually:

A. Uses dictionary
B. Is slower
C. Cuts words aggressively
D. Translates text

16. Which is an example of stemming?

A.

running → run

B.

running → runn

C.

better → good

D.

studies → study
17. Which NLP application detects positive/negative reviews?

A. Spam Detection
B. Translation
C. Sentiment Analysis
D. OCR

18. Which NLP application filters spam emails?

A. Machine Translation
B. Spam Detection
C. Speech Recognition
D. Tokenization

19. Computers mainly understand:

A. English
B. Hindi
C. Numbers
D. Images only

20. Correct NLP pipeline is:

A.

Tokenization → Raw Text → Model

B.

Raw Text → Tokenization → Stopword Removal → Lemmatization

C.

Model → Stopwords → Text

D.
Translation → Tokenization → AI