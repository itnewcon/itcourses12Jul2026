
PrinterLogic SaaS
Serverless printing
Virtual Queues
Cloud print management
Direct IP printing

YSoft SafeQ

Session Objectives:
    Understand what YSoft SafeQ is
    Learn Enterprise print management concepts
    Understand secure print release
    Learn print accounting and tracking
    Understand print quotas
    Learn follow-me printing concepts
    Simulate YSoft SafeQ features without needing software license


if 1000 employees print documents every day, how does a company know who printed what,
how much it cost, and whether confidential documents were printed

tracking
authentication
reports
secure printing

What is YSoft SafeQ ?
    it is an Enterprise print management solution used for:
        Secure Printing
        Print Tracking
        Cost Control
        User Authentication
        Follow-Me Printing
        Reporting
        Scanning workflows

    Large organizations use it to:
        Reduce printing costs
        Improve security
        Monitor usage
        Manage printers centrally

Key Features of YSoft SafeQ
    1. Secure Print Release
        Instead of printing immediately

        User Prints
            Job Stored Securely
                User Authentication
                    Print Released

        User Authentication
            Users can authenticate using:
                Username
                Password
                PIN
                ID Card
                RFID Badge
                Mobile App

        Follow-Me Printing
            Print job follows user
            Example:
                Print from office A
                Release in Office B

        Print Accounting
            Pages
            Color Usage
            User
            Department
            Printer
            Cost

        Quota management
            Example:
                Marketing = 100 pages/month
                Finance = 200 pages/month
                Students = 50 pages/ month

        Reporting   
            Generate reports:
                Top Users
                Most Used Printer
                Department Cost
                Monthly Usage

        
    Control System for All Printing Activity in an organization
    It ensures:
        Nothing prints without control
        Nothing prints without tracking | security

    
What is Enterprise Print Control ?
    Managing who prints
    What they print
    When they print
    Where they print
    how much they print


SafeQ Architecture
    User -> SafeQ server -> Authentication -> Print Queue -> Printer



Business Benefits
    Reduces paper waste
    Reduces printing cost
    Improves security
    Improves compliance
    Improves efficiency

workflow Automation
    SafeQ supports automation like:
        Scan to email
        Scan to folder

    Scan -> SafeQ -> Convert to PDf -> Email Automatically

SafeQ is used in:
    Banks
    Hospitals
    Universities
    Government
    Corporates

LAB Environment
    Server: PrintServerMS
    Client: Win11Client

    Users:
        student1
        finance1
        marketing1

Part 1 - Create SafeQ Folder
    Login to:
        PrintServerMS
    
    Open: C:\    

    Create: C:\SafeQ

    Inside Create:
        PendingJobs
        ReleasedJobs
        Reports
        Users
        Logs
        Quotas

    Final Structure:
        C:\SafeQ\PendingJobs
        C:\SafeQ\ReleasedJobs
        C:\SafeQ\Reports
        C:\SafeQ\Logs
        C:\SafeQ\Quotas

Part 2 - Share SafeQ Folder
    RC on C:\SafeQ
    Properties -> Sharing -> Advanced Sharing -> Share this folder (Enable)
    Share Name: SafeQ
    Add: Everyone
    Permissions: Read Change
    Apply

Part 3 - Create Virtual Printer
    Print Management
    Locate: MP2PDF
    Rename/Share: SafeQPrinter

    Share this printer (Enable)

Part 4 - Create User Quota File
    Open Notepad
    Create: C:\SafeQ\Quotas\UserQuota.csv
            User,QuotaPages,UsedPages
            student1,50,0
            finance1,100,0
            marketing1,75,0
    Save

Part 5 - Submit Print Job
    Login: Win11Client
    User: company\student1
    Create Notepad:
        confidential salary report
    Print: MP2PDF
    Save to: \\PrintServerMS\SafeQ\PendingJobs
    Filename: salary_report.pdf

Part 6 - Secure Release
    Open: C:\SafeQ\PendingJobs
        See: salary_report.pdf
        Username: student1
        PIN: 1234

        Approved

Part 7 - Release Print Job
    Move: salary_report.pdf
    From:   PendingJobs
    To: ReleasedJobs

Part 8 - Craete Print Accounting Log
    Open Notepad:
    Create: C:\SafeQ\Logs\PrintLog.csv
    Paste: User,Document, Pages,Cost,Status
           student1,salary_report.pdf,3,3,Released

Part 9 - Update User Quota
    Open: UserQuota.csv
    Before: student1,50,0
    After:
        student1,50,3

Part 10 - Multiple Users
    Add:
        finance1, budget_report.pdf,20,20,Released
        marketing1,poster.pdf,10,10,Released

    To:
        PrintLog.csv


Part 11 - Generate Usage Report
    Import-Csv C:\SafeQ\Logs\PrintLog.csv

    All Printing Activity

Part 12 - Department Usage Report
    Run: Import-Csv C:\SafeQ\Logs\PrintLog.csv | Group-Object User

    Print Jobs per User

Part 13 - Calculate Total Printing Cost
    Run: Import-Csv C:\SafeQ\Logs\PrintLog.csv | Measure_Object Cost -Sum

    Total Cost

Part 14 - Generate CSV Report
    Run:
        Import-Csv C:\SafeQ\Logs\PrintLog.csv | Expoert-Csv C:\SafeQ\Reports\MonthlyReport.csv -NoTypeInformation

        Verify: MonthlyReport.csv
        exists




FINAL RECAP
    YSoft SafeQ Overview
    Secure Release Printing
    Authentication
    Print Accounting
    Cost Tracking
    Quota Management
    Follow-Me Printing
    Reporting
    Enterprise Print Control Concepts


1. What is YSoft SafeQ primarily used for?
A. Video Editing
B. Enterprise Print Management
C. Database Backup
D. Network Cabling

2. Which feature helps protect confidential documents?
A. Secure Print Release
B. Screen Saver
C. Disk Cleanup
D. Windows Update

3. In Secure Print Release, a document is printed:
A. Immediately after clicking Print
B. After user authentication
C. After restarting Windows
D. After changing password

4. Which of the following can be used for user authentication?
A. Username/Password
B. PIN
C. ID Card
D. All of the Above

5. What is the purpose of Follow-Me Printing?
A. Increase printer speed
B. Release print jobs from another printer location
C. Install drivers automatically
D. Compress PDF files

6. What does print accounting track?
A. Users
B. Pages Printed
C. Printing Cost
D. All of the Above

7. Which folder stored waiting print jobs in the simulation?
A.
C:\SafeQ\Reports

B.
C:\SafeQ\PendingJobs

C.
C:\SafeQ\Logs

D.
C:\SafeQ\Users

8. Which folder stored released jobs?
A.
C:\SafeQ\ReleasedJobs

B.
C:\SafeQ\PendingJobs

C.
C:\SafeQ\Logs

D.
C:\SafeQ\Reports

9. Which printer was used in the simulation?
A. HP LaserJet
B. Canon Inkjet
C. Microsoft Print to PDF
D. Epson EcoTank

10. What happens before a secure print job is released?
A. Authentication
B. Reboot
C. Formatting
D. Defragmentation

11. Which file stored quota information?
A.
PrintLog.csv

B.
MonthlyReport.csv

C.
UserQuota.csv

D.
SafeQ.txt

12. What does quota management control?
A. Internet Speed
B. Printing Limits
C. CPU Usage
D. Memory Allocation

13. Which CSV field tracks pages already used?
A. User
B. QuotaPages
C. UsedPages
D. Status

14. What happens when a user exceeds quota?
A. Unlimited printing continues
B. Printing can be restricted
C. Windows shuts down
D. User account is deleted

15. Which file stored print accounting data?
A.
UserQuota.csv

B.
PrintLog.csv

C.
Config.csv

D.
Report.txt

16. Which field records printing cost?
A. User
B. Pages
C. Cost
D. Status

17. Which status indicates successful printing?
A. Failed
B. Waiting
C. Released
D. Offline

18. Which PowerShell cmdlet imports CSV data?
A.
Import-Csv

B.
Read-Csv

C.
Open-Csv

D.
Load-Csv

19. Which PowerShell cmdlet groups records by user?
A.
Group-Object

B.
Measure-Object

C.
Find-Object

D.
Sort-Object

20. Which PowerShell cmdlet calculates total cost?
A.
Export-Csv

B.
Measure-Object

C.
Get-Service

D.
Start-Service

21. Which feature allows print jobs to be released later?
A. Follow-Me Printing
B. Disk Cleanup
C. SNMP
D. DHCP

22. Which user was used in the authentication example?
A. admin1
B. student1
C. guest1
D. printer1

23. What was the simulated PIN?
A. 0000
B. 1111
C. 1234
D. 9999

24. Why do organizations use print tracking?
A. Cost Control
B. Auditing
C. Monitoring Usage
D. All of the Above

25. Which folder stored reports?
A.
C:\SafeQ\Reports

B.
C:\SafeQ\Users

C.
C:\SafeQ\PendingJobs

D.
C:\SafeQ\ReleasedJobs

26. Which command exports reports to CSV?

A.
Export-Csv

B.
Import-Csv

C.
Get-Printer

D.
Get-Service

27. Which of these is a benefit of enterprise print control?
A. Reduced Printing Costs
B. Better Security
C. Usage Visibility
D. All of the Above

28. Which simulation component acted as the accounting database?
A. CSV Log File
B. BIOS
C. Registry
D. Device Manager

29. Which simulation component acted as the secure print queue?
A. Reports Folder
B. PendingJobs Folder
C. Logs Folder
D. Users Folder

30. Why is YSoft SafeQ used in enterprises?
A. Security
B. Cost Tracking
C. Print Management
D. All of the Above







