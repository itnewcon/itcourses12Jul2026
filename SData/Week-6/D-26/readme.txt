Equitrac Overview

In previous session,
    Azure Billing Basics
    Cost Optimization
    VM Cost Management
    Cost Analysis
    VM Deallocation
    Resource Optimization

Equitrac is one of the most popular Enterprise print management solutions used for:
    Secure Printing
    Print Tracking
    Cost Allocation
    User Authentication
    Print Analytics

Learning Objectives
    Understand Equitrac architecture
    Learn Secure Release Printing
    Understand Cost Tracking
    Learn Follow-Me Printing
    Understand Print Accounting
    Simulate Equitrac workflow
    Understand real Enterprise deployment


Imagine employees accidentally print confidential salary reports and leav them on printers
Anyone walking near the pritner can see them. How do organizations solve this ?
    Should printing happen immediately after clicking print? No
    Enterprise use secure release printing solutions like Equitrac

Part 1 - What is Equitrac ?
    Equitrac is an Enterprise print management solution used for:
        Secure printing
        Cost tracking
        Quota management
        Print Analytics
        User Authentication
        Follow-me printing

    Why organizations use Equitrac
        confidential documents left at printer  -  secure release
        High printing Cost     -    Cost tracking
        Excessive Color Printing - Restrictions
        Unknown print ownership -   User tracking
        Multiple office printers    -   Central control

    Key Features
    1. Secure Release Printing
        workflow    
            User Prints
                Job Stored Securely
                    User Authentication
                        Job Releases


        Example:
            HR Prints salary report
            Without Equitrac:
                Document prints immediately
                Anyone can view it.     

            With Equitrac:
                Job held securely
                HR employee authenticates
                    username and Password
                    Employee Badge
                    Smart Card
                    PIN Code
                    Mobile App

                Then document prints

                                       

    2. Cost Tracking   
        Track:
            Pages printed
                Color Usage
                    Department Cost
                        User Consumption
                            Printer usage

        Organizations:
            Organizations know exactly who printed what

        

    3. Follow-Me Printing
        Print Once
        Release anywhere

        Example:
            User prints from: Floor 1
            Then walsk to: Floor 5
            Release documents there

            No need to print again
        

    4. User Authentication
        PIN
        Card Swipe
        Badge
        Mobile App


    5. Reporting and Analytics
        Equitrac generates reports:
            User reports
            Department Reports
            Cost Reports
            Environmental Reports

    6. Print Rules
        Equitrac can enforce rules:
            Force Duplex Printing
            Restrict Color Printing
            Prin Quotas
            Department Limits
            Cost Controls
    

    A bank has:
        5000 employees
        300 printers

        Equitract provides:
            Secure Printing
            Audit Logs
            Cost Tracking
            Compliance Reporting


    Equitrac Components
        Main Components:        
            Equitrac Server
            Central management server

            Database
            Stores print activity

            Print Queue
            Stores held jobs

            User Authentication
            Verifies user identity

            Reporting Engine
            Generates reports


    Why track print cost ?
        Reduce Waste
        Charge Departments
        Monitor usage

    Just as banks track money
    Equitrac tracks printing

Goal: Simulate Secure Release Printing + Cost Tracking Without Equitrac
    Don't have:
        Equitrac License, Printers, Card Readers

 We using:
    Windows Server VM (PrintServerMS)
    Windows Client VM (Win11Client)
    Microsoft Print to PDF
    Shared Folder
    Active Directory Users

What we will build:
    Users Prints
        Document Goes to Secure Folder 
            Job Waits
                User Authentication Simulation
                    Admin Releases Job
                        Cost Logged
                            Reporting Generated

    LAB Requirements
        Use:
            Server Machine
                PrintServerMS
                Login: company\Adminstrator

        Client Machine:
            Win11Client
            Login: company\student1

        
    Part 1 - Login to Print Server
        connect using RDP
        Login:
            company\Administrator

        Wait until desktop appears

   Part 2 - Create Secure Release Structure
        open:
            File Explorer
                C:\SecureRelease
            open it:
                Create 3 folders:
                    Pending
                    Released
                    Logs

            Final Structure:
                C:\SecureRelease\Pending
                C:\SecureRelease\Released
                C:\SecureRelease\Logs
            
            Verify Folder Exist
    
    Part 3 - Share Secure Folder
        RC:
            C:\SecureRelease
        
        Click:
            Properties
        Open:
            SHaring Tab
        Click:  
            Advanced Sharing

        Tick:
            Share this folder

        Share Name:
            SecureRelease


        Press:
            Permissions

            Add:
                Everyone

            Allow:
                Read
                Change

            Apply -> Ok

         
    Part 4 - Verify Network Access
        Open CMD
        Run: hostname
             PrintServerMS

    Part 5 - Create Test Users
        Server Manager -> Tools -> Active Directory Users and Computers
        Open: company.local
        RC: Users
        Select: New -> User
        Create: User 1
                    student1 
                    Password
        
                User 2:
                    finance1
                    password

    
    Part 6 - Create Shared Printer
        Open: Print Management
        Expand:
            Print Servers
                -> PrintServerMS
                -> Printers

            RC on Printer
                Properties
            
            Open: Sharing Tab
            Enable:
                Share this Printer
            
            Printer Name:
                SecurePrinter
            Apply

    
    Part 7 - Connect Client Machine
        RDP to: Win11Client
        Login: company\student1

    Part 8 - Verify Shared Folder Access
        Press: Win + R
        Type:   \\PrintServerMS\SecureRelease
        Press Enter

        You should see:
            Pending
            Released
            Logs

        If prompted:
            Use:
                company\student1
            
Part 9 - Create Test Document
    Notepad
        salary.txt
            confidential salary report

    File -> Print
        Choose: SecurePrinter
        Click: Print

    Save Location:
        \\PrintServerMS\SecureRelease\Pending
        salary_report.pdf

        Save

Part 10 - Verify Pending Queue
    PrintServerMS
    Open:
        C:\SecureRelease\Pending

    You sould see:
        salary_report.pdf

    Job waiting securely
    This is Secure Release Queue

    who owns salary_report.pdf
        student1
        PIN: 1234

Part 11 - Release Print Job
    Move File
    From:
        Pending to Released

    User authenticated
    Job Released

Part 12 - Create Cost Tracking Log
    Open:
        Notepad:
            Type:
                User, Document, Pages, Cost, Status
                student1, salary_report.pdf,3, 3, Released
        Save:
            C:\SecureRelease\Logs\PrintLog.csv

    
Part 13 - Read Cost Log
    Import-Csv C:\SecureRelease\Logs\PrintLog.csv

Part 14 - Calculate Total Cost
    Import-Csv C:\SecureRelease\Logs\PrintLog.csv | Measure-Object Cost -Sum

    Observer: Total Print Cost

Part 15 - Generate Usage Report
    Import-Csv C:\SecureRelease\Logs\PrintLog.csv | Group-Object User

    Shows:
        User activity summary


Troubleshooting:
    Can not login:
        Verify Domain Joined
                DNS
                AD User Exist

Secure Release Printing
Authentication Workflow
Pending Queue
Cost Tracking
Reporting
User Accountability
Enterprise Print Governance        