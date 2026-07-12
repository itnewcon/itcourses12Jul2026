Capstone Project 
Enterprise Print Management System on Azure

Project Problem Statement

You company ABC Technologies has:
    500 employees
    Multiple departments:
        HR
        Finance
        Marketing
        IT

    Hybrid work model
    employees work from office and home

Current Problems:
    No centralized printer Management
    No user authentication
    No print tracking
    No cost control
    No monitoring
    Confidential documents are left on printers
    IT team manually installs printers
    No reporting system

Business Requirement
    Build a centralized print management solution that provides:

    User Management
        Active Directory
        Users
        Groups
        Authentication

    Printing
        Shared Printers
        Cloud printing
        Secure release
        Virtual queues

    Cost Tracking
        Page count
        Department usage
        Cost reports

    Monitoring  
        SNMP
        WMI
        PowerShell Monitoring

    Reporting
        CSV reports
        Usage reports
        Department reports

Project Goals
    Azure VM
    Windows Server
    Active Directory
    Domain Controller
    Users and Groups
    Shared Printer
    Cloud Printing
    Print Tracking
    Monitoring
    Reporting


Final Architecture
                    Azure
                      │
                      │
          ┌────────────────────┐
          │ PrintServerMS      │
          │ Windows Server     │
          │ AD DS              │
          │ DNS                │
          │ Print Services     │
          └─────────┬──────────┘
                    │
                    │
     ┌──────────────┴──────────────┐
     │                             │
     │                             │
┌────────────┐             ┌────────────┐
│ Win11Client│             │ Cloud Queue│
│ Student PC │             │ Simulation │
└────────────┘             └────────────┘

                    │
                    ▼

          Monitoring & Reports





Step 1 - Login Azure Portal
Step 2 - Verify VMs exist
         PrintServerMS = 10.0.0.4
         Win11Client│= 10.0.0.5
Step 3 - Verify Private IPs
        Same Subnet

    
Verify Domain Controller
    Step 1 - RDP: PrintServerMS
             Login: company\Administrator

    Step 2 - Open Command Prompt
            Run: hostname
                 whoami
                 systeminfo | findstr Domain

Verify Active Directory
    Server Manager
        Tools
        Active Directory Users and Computers

    Verify Users
        student1
        finance1
        marketing1

    Verify Groups
        Students
        Finance
        Marketing


Create Printer
    Open:
        Print Management
        Name: CorporatePrinter
        Enable Sharing

Test Shared Printer
    Login: Win11Client
           company/student1

           Win+R
           \\PrintServerMS

           Double click printer
           Expected: Connected

Cloud Printing
    C:\CloudPrint
    Create:
        Queues
        Released
        Logs

    Share: CloudPrint
    Client prints document:
        CloudIPPrinter
        p2pdf
    Save to:
        \\PrintServerMS\CloudPrint\Queues

Secure Release
    Open: Queues 
    See: report.pdf
         student1
         PIN:1234

    Move file:
        Queues -> Released

    Secure Release Complete

Cost Tracking
    Create: C:\CloudPrint\Logs\PrintLog.csv
    Type:
        User,Document,Pages,Cost,Status
        student1,report.pdf,3,3,Released

    Verify:
        PowerShell:

    Reporting:
        Import-Csv path to printlog.csv | Export-Csv pathtoMontlyReport.csv -NoTypeInformation

        Verify: MonthlyReport.csv
        
    WMI Monitoring  
        Get-Printer

    Monitor Printer
        Get-PrintJob

Final Dashboard Report
    Import-Csv Path2PrintLog.csv | Group-Object User

    Total Cost:


Project Checklist
    Infrastructure
        Azure VM Created
        Windows Server Installed
        Windows 11 Client Installed

    Active Directory
        Domain Controller
        Users Created
        Groups Created

    Printing
        Shared Printer
        Cloud Queue
        Scure Release

    Reporting
        CSV Reports
        User Reports
        Cost Reports

    Monitoring
        WMI
        SNMP
        PowerShell

    
Summary:
    ABC Technologies needed a centralized Enterprise printing solution.
    We deployed a windows server on Azure
    Configured AD
    Created Users
    and groups,
    Deployed shared printing,
    Implemented cloud printing,
    added secure release functionality,
    tracked printing costs,
    generated reports and 
    monitored the environment using WMI, and PowerShell

    This solution improves security, visibility, accountability and cost control
    while supporting Hybrid work environment.

Participants should submit:
    Screenshots:
        Azure VM
        AD 
        Users and Groups
        Share Printer
        Cloud Queue
        Secure Release
        PrintLog.csv
        MonthlyReport.csv
        PowerShell Monitoring outputs
        Final Architecture Diagram


1. What was the main goal of the capstone project?
A. Build a gaming application
B. Build an enterprise print management solution
C. Create a social media website
D. Create a mobile game

2. Which cloud platform was used in the project?
A. AWS
B. Google Cloud
C. Azure
D. Oracle Cloud

3. What was the name of the Windows Server VM?
A. Win11Client
B. PrintServerMS
C. CloudPrinter01
D. ADServer

4. What was the name of the client machine?
A. PrintServerMS
B. AzureClient
C. Win11Client
D. PrinterVM

5. Which server role was installed for Active Directory?
A. DNS Client
B. DHCP Client
C. AD DS
D. IIS

6. What does AD DS stand for?
A. Active Data Services
B. Active Directory Domain Services
C. Application Deployment Services
D. Azure Domain Storage

7. Which domain was used in the lab?
A. abc.com
B. company.local
C. azure.local
D. print.local

8. Which command displays the current logged-in user?
A.
hostname

B.
whoami

C.
ipconfig

D.
ping

9. Which command displays the computer name?
A.

hostname

B.
whoami

C.
net user

D.
dir

10. Which tool is used to manage users in Active Directory?
A. Registry Editor
B. Active Directory Users and Computers
C. Task Scheduler
D. Device Manager

11. Which users were created in the project?
A. student1
B. finance1
C. marketing1
D. All of the Above

12. Which printer was used for simulation?
A. HP LaserJet
B. Canon Inkjet
C. Microsoft Print to PDF
D. Epson EcoTank

13. What was the shared printer name used in the project?
A. SafeQPrinter
B. CorporatePrinter
C. AzurePrinter
D. CloudQueue

14. Which folder stored cloud print jobs waiting for release?
A.
C:\CloudPrint\Released

B.
C:\CloudPrint\Queues

C.
C:\CloudPrint\Logs

D.
C:\CloudPrint\Reports


15. Which folder stored released jobs?
A.
C:\CloudPrint\Released

B.
C:\CloudPrint\Queues

C.
C:\CloudPrint\Logs

D.
C:\CloudPrint\Users

16. What is Secure Release Printing?
A. Immediate printing without authentication
B. Printing after user authentication
C. Printing after reboot
D. Printing after update

17. Which credentials were used in the simulation?
A. Username and PIN
B. MAC Address
C. BIOS Password
D. Public IP

18. Which file tracked print jobs and costs?
A.
PrintLog.csv

B.
Users.csv

C.
Config.csv

D.
Report.txt

19. Which CSV column stored printing cost?
A. User
B. Pages
C. Cost
D. Status

20. Which PowerShell cmdlet imports CSV data?
A.
Import-Csv

B.
Open-Csv

C.
Load-Csv

D.
Read-Csv

21. Which PowerShell cmdlet exports CSV reports?
A.
Import-Csv

B.
Export-Csv

C.
Save-Csv

D.
Write-Csv

22. Which command displays installed printers?
A.
Get-Printer

B.
Get-VM

C.
Get-User

D.
Get-Service

23. Which command displays print jobs?
A.
Get-PrintJob

B.
Get-Process

C.
Get-NetIPConfiguration

D.
Get-ADUser

24. Which monitoring technology was used for printer monitoring?
A. SNMP
B. WMI
C. PowerShell
D. All of the Above

25. What does SNMP stand for?
A. Secure Network Management Protocol
B. Simple Network Management Protocol
C. System Network Monitoring Process
D. Standard Network Management Program

26. Which service was installed for SNMP monitoring?
A. DNS Service
B. SNMP Service
C. DHCP Service
D. IIS Service

27. Which report file was generated?
A.
MonthlyReport.csv

B.
AzureReport.csv

C.
PrinterReport.docx

D.
UsersReport.txt

28. Why is cost tracking important?
A. Reduce waste
B. Department billing
C. Monitor usage
D. All of the Above

29. Which project component provided authentication?
A. Active Directory
B. Calculator
C. Paint
D. Notepad

30. Which project components were included in the final solution?
A. Azure VM
B. Active Directory
C. Cloud Printing and Monitoring
D. All of the Above








