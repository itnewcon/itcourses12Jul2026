Users and Groups

Active Directory Users, Groups and Security Groups

We learned Active Directory basics
Installed AD DS role
Created Domain Controller
Created enterprise domain
Learned LDAP concepts

Today we will manage: Users and Groups
    Users
    Departments
    Access Control
    Security Groups

If a company has:
    500 HR employees
    300 Finance employees
    200 IT employees

    Will Administrator manually assign permissions one-by-one ?
    No

    Enterprises use:
        Groups
        Security Groups
        Centralized permissions

Learning Objectives:
    Understand AD users and groups
    Learn security groups
    Understand access control
    Create users in Active Directory
    Create groups in Active Directory
    Add users to groups
    Understand enterprise access management

    These are daily Administrator tasks in companies.

In a company with 500 employees, how do we give access to printers, files and applications ?
    We don't configure permissions individually,
    instead: Users are placed into groups
             Permissions assigned to groups

             This makes management easier

What is an AD user ?
    A user in active Directory represents:
    An employee or person who can log in to the domain.

    Users:
        admin
        hruser

        COMPANY\Administrator
        COMPANY\hr.user
        COMPANY\finance.user

    Users can:
        Login to domain
        Access printers
        Access files
        Access applications

What is a Group ?
    A group is collection of users.

    Instead of assigning permissions individually:
        We assign permissions to groups

    HR team group
        contains:
            hr.user1
            hr.user2
            hr.manager

    Finance-Team
    Print-Users
    IT-Team

Why groups are important ?
    Imagine 100 employees need printer access.
    Without groups:
        Configure 100 users separately

    With groups:
        Create one group
        Add user
        Assign permission once

    Centralized Permissions - Easier management
    Department control  -  HR vs IT access
    Printer permissions - Restrict access
    Security    -   Conrolled authentication


What is Security Group ?
    A group used for access control and permissions

    Security groups control:
        Printer access
        File access
        Folder permissions
        Application access
        Policies

Enterprise Example:
    Group:
        HR-Users
            Permissions:
                HR printer access
                HR shared folder access

        employee added to group automatically get access

Common Group Types
    HR Users    - HR department
    IT Admins   - Technical team
    Finance Users - Finance printers
    Print Operators - Printer management


Why important in enterprise printing
    PrinterLogic uses groups
    SAFEQ uses AD groups
    Equitrac control printing throug groups

authentication flow
    User Login -> AD authentication -> Group Membership Check -> Printer Access Granted


What happens if user is not part of authorized group ?
    Access Denied

Real Enterprise Scenario
    Department
    HR          -  HR printer only
    Finance     -  Finance printer
    IT          -  All printers


LAB Objectives
    Open Active Directory
    Create Organizational Units (OU)
    Create AD Users
    Create security groups
    Add users into groups
    Verify group Membership

Requirements
    Windows Server VM
    AD Domain Controller Installed
    RDP Access

Before starting:
    Have AD DS installed
    Be promoted as Domain Controller

Part 1 - Start Azure VM
    Step 1 - Open Portal
        Go to: https://portal.azure.com

    Step 2 - Login
        Azure Dashboard Opens

    Step 3 - Open Virtual Machines
        Virtual Machines
        Click it.

    Step 4 - Open you VM
        LAB-PRINT-SERVER

    Step 5 - Check VM Status
        Should see: Running

Part 2 - Connect using RDP
    Step 6 - Open RDP Connection  
        Inside VM Page click:
            Connect -> RDP

    Step 7 - Download RDP File
        Download RDP File -> Open

    Step 8 - Security Popup
        Connect

    Step 9 - Enter Username
        company\john.doe

    Step 10 - Enter Password
        Ok

    Step 11 - Certificate Warning
        Yes

    Windows Server desktop Opens

Part 3 - Open Active Directory Users and Computers
    Step 13 - Open Server Manager
    Step 14 - Open Tools Menu
        Tools (top right corner)
    Step 15 - Open AD Users and Computers
        Click: Active Directory Users and Computers

        AD Console opens

Part 4 - Create Organizational Units (OU)
    What is OU ?
        OU means: Organizational Unit

    Used to organize:
        Users
        Departments
        Groups

    Step 16 - Expand Domain
        company.local
    
    Step 17 - Create HR OU
        RC company.local
        Click: New -> Organizational Unit

    Step 18 - Enter OU Name
        Type: HR
        Click: OK

        HR OU Created

    Step 19 - Create Finance OU
        Repeat same steps
        Create: Finance

    Step 20 - Create IT OU
        Repeat again
        Create: IT

    OUs completed


Part 5 - Create Users
    Step 21 - Create HR User
        RC HR 
        Click: New -> User

    Step 22 - Enter User Details
        First Name
            John
        
        Last Name
            Doe

        Full Name: Auto-filled

        User Logon Name
            Type: john.doe

    Step 23 - Set Password
        Pass@123

        Untick:
            User must change password at next logon

        Tick: Password never expires
        Click: Next
        
    Step 24 - Finish
        Click: Finish

        User created successfully


    STEP 25 — Create Finance User

        Repeat steps.
        Example:
            Field	    Value
            First Name	Alice
            Last Name	Smith
            Username	alice.smith

    STEP 26 — Create IT User
        Example:

            Field	    Value
            First Name	Mike
            Last Name	Admin
            Username	mike.admin    


Part 6 - Create Security Groups
    What is Security Group ?
        Used to:
            Control Permissions
            Control Printers
            Manage access

    Step 27 - Create HR Group
        RC HR
        Click: New -> Group

        Enter Group Name
    Step 28 - Enter Group Name
        Type: HR-Users

    Step 29 - Group Scope
        Select: Global

    Step 30 - Group Type
        Select: Security

    Step 31 - Create Group
        Click: Ok
    

    Step 32 - Create Finance Group
        Create: Finance-Users
    
    Step 33 - Create IT Group
        Create: IT-Admins

    Security Groups Completed

Part 7 - Add Users into Groups
    Step 34 - Open HR Group
        Double Click: HR-Users
    
    Step 35 - Open Members Tab
        Click: Members

    Step 36 - Add User
        Click: Add
        
    Step 37 - Enter Username
        Type: john.doe


    Step 38 - Validate User
        Click: Check Names

        Username becomes underlined
        This means valid user found

    Step 39 - Click OK
        User added into group



Part 8 - Verify Group Membership    
    Step 40 - Open User
        double click: john.doe

    Step 41 - Open "Member Of" tab
        Click: Member Of

        You should see: HR-Users

Part 9 - Test Login
    Step 42 - Open New RDP Session
        Login Using:
            company\john.doe

    Step 43 - Enter Password
        Domain user login successful

What you Learned
    Active Directory Management
    OU Structure
    User Createion
    Security Groups
    Group memberships
    Enterprise Authentication

Use Case

Group
HR-Users    -   HR Printers
Finance-Users   - Finance Printers
IT-Admins   -     All Systems


Final Understanding
    Enterprise Users
    Department groups
    Security-based authentication system

    This is the foundation for:
        Secure printing
        LDAP authentication
        PrinterLogic
        SAFEQ
        Equitrac
        Universal Print Integration
    
Today you learned how enterprises centrally manage users and permissions 
using AD security groups.












































when user couldn't login RDP FIX IT
Open:

Server Manager

Then:

Tools
    -> Active Directory Users and Computers

This is the standard Microsoft console.

Then Do This
Step 1
    Expand:
        company.local
Step 2
    Open:
    Users
    or your OU where john.doe exists.

Step 3
    Find:
        john.doe
        Right-click user → Properties.

Step 4
    Open:
        Member Of tab.

Step 5

Click: Add
Type: Remote Desktop Users

Click: Check Names
OK
Apply
OK
Then Retry RDP

Use:
    Username:COMPANY\john.doe
    Password: Password@123

It should work now.









NOW FIX ANOTHER ISSUE

Fix Remote Desktop Logon Rights

Login as:
    COMPANY\azureadmin

Step 1 — Open Security Policy
    Press:
        Windows + R

    Type:
        secpol.msc

    Press Enter.

Step 2 — Navigate
    Go to:
        Security Settings
            -> Local Policies
                -> User Rights Assignment
Step 3 — Open Policy
    Find:
        Allow log on through Remote Desktop Services

    Double click it.

Step 4 — Add Group
    Click:
        Add User or Group

    Type:
        Remote Desktop Users

    Click:
        Check Names
    OK
    Apply

Step 5 — Force Policy Update
    Open powershell as Administrator:

    Run:
        gpupdate /force

    Wait until completed.

Step 6 — Retry RDP
    Now login with:

    Username:
        COMPANY\john.doe

    Password:
        your password