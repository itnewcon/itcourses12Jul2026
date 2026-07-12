Data Security
    What is Data Security?
    Encryption at Rest
    Encryption at Transit
    IAM - Identity Access Management
    RBAC - Role Based Access Control
    PII masking
    Compliance Basics


How companies protect data
How Encryption works
How access control works
How sensitive data is hidden
Why compliance is important




Company store:
    customer data
    credit card data
    salary data
    medical records

    What happens if hackers access it ?
    Problems:
        Financial Loss
        Legal penalties
        Reputation damage
        Customer trust lost

    Therefore every company needs:
        Data Security

    What is Data Security ?
        Data Security means:
            Protecting data from unauthorized access, misuse, theft, or destruction

    
    Door Lock
    Gate Lock
    Security Camera
    Security Guard

    Similarly for data:
        Encryption
        Authentication
        Authorization
        Monitoring
    
    Security Goals
    3 main goals:

    1. Confidentiality - only authorized users see data
    2. Integrity    -   Data cannot be modified improperly
    3. Availability -  Data available when needed

Customer Salary Data
    Employee = Not Allowed
    HR Manager = Allowed

    This ensures Confidentiality


Encryption Basics
    Converting readable data into unreadable format

    Original data:
        Salary=100000
    
    Encrypted Data:
        XBA9K2P7MS

    Without Key:
        Nobody can understand it

    Plain Text
        Encryption
            Cipher Text
                Decryption
                    Original data

    

    Why Encryption ?
        Protects:
            Databases
            Files
            Emails
            APIs
            Cloud Storage

Part 3 - Encryption at REST
    What is "At Rest"?
        Data stored somewhere.

        Database
        Hard Disk
        Cloud Storage
        Data Lake

    Data Stored in:
        customer.csv

        inside server:

        This data is: AT REST

    Example:
        Amazon S3 [ storage - accessible using url ]
        Azure Blob Storage
        SQL Database
        MySQL Database

    Stored data should be encrypted

    Database
        Encryption
            Encrypted Storage

    Why encryption at Rest ?
        Suppose:
            Laptop stolen
            Hard Disk stolen
            Cloud account compromised
        
        Encrypted files remain protected

        Hands-On 

            message = "Salary=100000"
            encrypted = message[::-1]
            print(encrypted)

            000001 = yralaS

            Not real encryption but helps understand concept

    
Part 4 - Encryption in Transit
    What is in Transit ?
        Data moving from one location to another

        Browser -> Website
        Application -> Database
        API -> Server

        Data travels through network

    Without encryption:
        Hackers can intercept data

        Solution:
            https:\\
            SSL
            TLS

        unsafe: http:\\
        safe: https:\\

        S means Secure

    Only server can decrypt

    At Rest - stored data
    In transit - Moving data


IAM - Identity and Access Management
    What is IAM ?
        IAM means:
            Managing who can access what

    
    IAM answers:
        who are you ? Authentication

        What can you access ? Authorization

    
    Users:
        Admin
        Data Engineer
        Analyst
        Viewer

        Each gets different permissions

    Admin - Full
    Engineer - RW
    Analyst - R
    Viewer - Limited

Popular IAM Systems
    AWS IAM
    Azure IAM
    Google Cloud IAM



Part 6 - RBAC (Role-Based Access Control)
    Access granted based on Role

    Roles:
        Admin
        Manager
        Employee

    Permissions assigned to role
    Users inherit permissions

    Role 
        Permissions
            Users

    Data Analyst
        Read Tables
        Run Reports

       can't access: Delete Database

    Example:

        role = "Analyst"

        if role == "Admin":
            print("Full Access")

        elif role == "Analyst":
            print("Read Only")

        else:
            print("Limited Access")           

Why RBAC ?
    permission assigned individually
    difficult to manage

    With RBAC:
        Assign role once
        Much easier

PII Masking
    What is PII
        Personally Identifiable Information
        Information that identifies a person

    Examples:
        Name
        Email
        Phone Number
        Adhar Number


    PII Masking: Hide sensitive data
        Name: Rahul Sharma
        Phone: 9876543210       

        Name: R**** S*****
        Phone: ******3210

        phone = "9876543210"

        masked = "******" + phone[-4:]

        print(masked)


        email = "rahul@gmail.com"

        masked = email[0] + "*****@gmail.com"

        print(masked)


    Privacy Protecting
    Reduced Risk
    Safer testing Environments


Part 8 - Compliance Basics
    Following laws, regulations, and standards
    Governments require companies to protect data

    Failure can lead to:
        Heavy fines
        Legal action
        Reputation damage

    Delete my person data


    Example:

    customer = {
        "name": "Rahul Sharma",
        "phone": "9876543210"
    }

    masked_phone = "******" + customer["phone"][-4:]

    print("Name:", customer["name"])
    print("Phone:", masked_phone)


Q1. What is Data Security?
    Protecting data from unauthorized access, misuse, theft, or destruction.

Q2. What is Encryption?
    Converting readable data into unreadable format.

Q3. Difference between Encryption at Rest and In Transit?
    At Rest	In Transit
    Stored Data	Moving Data
    Database	Network
    Disk	API Call

Q4. What is IAM?
    Identity and Access Management.
    Controls who can access what.

Q5. What is RBAC?
    Role-Based Access Control.
    Permissions assigned through roles.

Q6. What is PII?
    Personally Identifiable Information.
    Examples:
        Name
        Email
        Phone
        Aadhaar

Q7. Why Mask PII?
    Protect sensitive customer information.

Q8. What is Compliance?
    Following legal and security requirements.

One-Line Definitions
Encryption at Rest = Protect stored data
Encryption in Transit = Protect moving data
IAM = Who can access what
RBAC = Access based on roles
PII Masking = Hide sensitive information
Compliance = Follow security and privacy regulations



Q1. What is the primary goal of Data Security?
A. Increase internet speed
B. Protect data from unauthorized access
C. Install software
D. Create dashboards

Q2. What is Encryption?
A. Deleting data
B. Compressing files
C. Converting readable data into unreadable format
D. Copying data

Q3. Which of the following is an example of Encryption at Rest?
A. Data traveling through HTTPS
B. Data stored in a database
C. API communication
D. Video streaming

Q4. Which of the following is an example of Encryption in Transit?
A. Database backup file
B. Data stored on hard disk
C. Data moving between browser and server
D. Data warehouse table

Q5. What does IAM stand for?
A. Information Access Module
B. Identity and Access Management
C. Internal Authorization Manager
D. Integrated Access Method

Q6. IAM mainly answers which two questions?
A. Where is data stored? and Who owns data?
B. Who are you? and What can you access?
C. How much storage? and How much memory?
D. When was data created? and When was it deleted?

Q7. What does RBAC stand for?
A. Role-Based Access Control
B. Rule-Based Application Control
C. Remote Backup Access Center
D. Resource-Based Authorization Code

Q8. Which of the following is PII (Personally Identifiable Information)?
A. Email Address
B. Phone Number
C. Aadhaar Number
D. All of the Above

Q9. What is the purpose of PII Masking?
A. Increase database performance
B. Hide sensitive personal information
C. Create backups
D. Compress data