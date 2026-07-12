PrinterLogic SaaS

Equitrac Overview
Secure Release Printing
Follow-Me Printing
Cost Tracking
Enterprise Print Analytics
Secure Print workflows

PrinterLogic is known for:
    Serverless Printing
    Cloud-Based Print Management
    Printer Deployment
    Centralized Administration
    Direct IP Printing
    Reduced Print Server Dependency

Learning Objectives
    Understand SaaS Printing
    Learn PrinterLogic architecture
    Understand serverless printing
    Learn cloud-managed printing
    Understand Virtual Queues
    Simulate PrinterLogic workflows
    Compare traditional vs SaaS printing

Your company has 500 employees working from home,
Will you ask IT team to manually install printers for everyone?
    How can organization manage printing remotely ?

    Cloud
    Central Management

What is SaaS Printing ?
    SaaS = Software as a Service

    Printing managed from cloud

    Traditional Printing:
        User -> Print Server -> Printer

    SaaS Printing:
        User -> Cloud Platform -> Printer /Queue

    What Problems Does SaaS printing Solve ?
        
        Print server fail   -   Serverless Printing
        Manual Installation -   Central Deployment
        Remote Workers  -   Internet-based management
        Driver Problems -   Simplified Deployment
        Multiple Offices    -   Central Control

    Centralized Management  
        Admin Controls:
            Printers
            Users
            Policies
            Queues
            Reports

        Cloud Queue
            Jobs stay:
                Virtual Queue

            Until:
                Released
                Printed
                Cancelled

        Zero Trust/ Authenticaion
            User identify matters

            Username
            PIN


    Server - PrintServerMS

    Client - Win11Client

    Tools : Microsoft Print to PDF
            Shared Folders
            CSV logs
            Powershell
            Virtual Queues


Build SaaS Printing Simulation

Part 1 - Login to PrintServerMS
    RDP to: PrintServerMS
    Login: company\Administrator

Part 2 - Create SaaS Printing Structure
    Open: File Explorer
    Go: C:\
    Create folder: CloudPrint
    Inside Create:  
        Queues
        Completed
        Logs
        Users

    Final Structure:
        C:\CloudPrint\Queues
        C:\CloudPrint\Completed
        C:\CloudPrint\Logs
        C:\CloudPrint\Users

Part 3 - Share CloudPrint Folder
    RC: C:\CloudPrint
    Select: 
        Properties
            Sharing
            Advanced Sharing

        Enable:
            Share this Folder

        Share Name:
            CloudPrint

        Click: Permissions
        Add: Everyone
        Allow: Read, Change
        Apply


Part 4 - Create Virtual Printer Queue
    Open: Print Management
    Expand: Print servers
                Printers
            
    Find: Microsoft Print to PDF or any other printer
    Rename/ share as: CloudPrinter01
    Enable: Share this printer
    Share Name: CloudPrinter01
    Apply

Part 5 - Create Queue Tracking File
    Open Notepad:
        QueueID, User, Document, Status
    Save:
        C:\CloudPrint\Logs\QueueLog.csv

Part 6 - Login to Client Machine
    RDP:
        Win11Client
    
    Login:
        company\student1

    
Part 7 - Connect to Cloud Folder
    Win + R
    Type: \\PrintServerMS\CloudPrint
    Enter
    Verify Folders Visible

Part 8 - Create Document
    Open: Notepad
    Type: Quarterly Financial Report   
    Save: Desktop\report.txt

Part 9 - Submit Job to Virtual Queue
    File: Print
    Choose: Microsoft Print to PDF
    Save destination: \\PrintServerMS\CloudPrint\Queues
    job001.pdf

    Save

Part 10 - Queue Entry
    Open: C:\CloudPrint\Logs\QueueLog.csv
    Add:
        001, student1, job001.pdf, Queued

    Save

    It means: Cloud queue received print request


Part 11 - View Queue
    On PrintServerMS:
        Open:
            C:\CloudPrint\Queues

        job001.pdf


    Means ? Queue stores jobs before release

Part 12 - Simulate Authenticaion   
    who owns job001.pdf ? student 1
    Authenticaion: student1  PIN:1234

    Approved

Part 13 - Release Job
    Move:
    From:   
        C:\CloudPrint\Queues
    
    To:
        C:\CloudPrint\Completed

    Means ? Cloud queue processed request


Part 14 - Update Queue Status
    QueueLog.csv
    001, student1, job001.pdf, Released

    Save

Part 15 - View Queue Analytics
    Open Powershell
    Run:
        Import-Csv C:\CloudPrint\Logs\QueueLog.csv

        Observer Details:
    
Part 16 - Count Jobs
    Run: Import-Csv C:\CloudPrint\Logs\QueueLog.csv | Group-Object Status

    Observer: Queued ?
              Released ?


Part 17 - Simulate Multiple Users
    Add: 
        002, finance1, budget.pdf, Queued
        003, marketing1, poster.pdf, Queued

    Save

    Run:
        Import-Csv C:\CloudPrint\Logs\QueueLog.csv

    Observe: Multiple users , Multiple jobs

Part 18 - Simulate Failed Queue
    QueueLog.csv
    001, student1, report2.pdf, Failed


Part 19 - Generate Queue Report
    Run : 
        Import-Csv C:\CloudPrint\Logs\QueueLog.csv | Export-Csv C:\CloudPrint\Logs\QueueReport.csv -NoTypeInformation

    Verify:
        QueueReport.csv

    Exists


Enterprise Mapping

SharedFolder - CloudQueue
QueueLog.csv - SaaS Database
Queue Folder - Virtual Queue
Move File - release print
Powershell Reports - Analytics Dashboard

Quick Recap:
    SaaS Printing
    Cloud Queue
    Authenticaion Workflow
    Queue Release Process
    Analytics
    Multi-user Printing
    Reporting