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

        Instead of assigning permissions to every user, we assign permissions to group.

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

