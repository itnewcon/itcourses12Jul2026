
Demonstrate the complete solution
Validate all components
Troubleshoot common issues
Answer questions
Review Key concepts
Verify Azure Infrastructure
Verify AD
Verify Print Server
Verify Cloud Printing
Verify Monitoring


What happens if a company printer stops working and 500 employees cannot print

Company:
    ABC Technologies

    Requirements:
        Azure VM
        DC
        Users
        Groups
        Shared Printer
        Cloud Queue
        Monitoring
        Reporting

    You are the System Administrator
    Your job:
        Verify
        Troubleshoot
        Support
        Deploy

Printer Verification
    Print Management
    Verify: CorporatePrinter
    exists

    PowerShell (Run as Administrator)
        Run: Get-Printer


    Login to Client Machine by company\student1
    Run Window: \\PrintServerMS

    Should see: CorporatePrinter
    Visible
    Double Click: Printer
    Connect

Cloud Printing Test
    Save: \\PrintServerMS\CloudPrint\Queues

Secure Release Test
    Copy from Queues to Released

Cost Tracking Test
    PrintLog.csv
    student1,FinalDemo.pdf,5,5,Released

    PowerShell:
        Run: Import-Csv path2Printing.csv

Reporting Test
    Import-Csv C:\CloudPrint\Logs\PrintLog.csv |
    Export-Csv C:\CloudPrint\Logs\FinalReport.csv -NoTypeInformation    

    Verify FinalReport.csv

Monitoring Test
    Run: Get-Printer
    Run: Get-PrintJob

    Run: Get-Service SNMP
         Running


Complete workflow   
    User Login
        Create Document
            Print 2 PDF
                Cloud Queue
                    Authentication
                        Release Job
                            Cost Tracking
                                Reporting
                                    Monitoring



Troubleshooting Demonstration
Scenario 1: Print Job Stuck
    Job remains in queue
    Solution:


Scenario 2: User Cannot Print
    Access Denined
    Solution

Scenario 3: Printer Offline
    Printer unavailable
    Solution

Scenario 4: RDP Not Working    
    Cannot Connect to VM
    Solution

Scenario 5: AD Login Failure
    Domain authentication fails
    Solution

Scenario 6: Cloud Queue Not Working
Problem:
Virtual queue unavailable.

Assignment 1 – User Cannot See Shared Printer
Problem

User john.smith logs into the Windows 11 client.


Assignment 2 – Access Denied While Printing
Problem

User:
abcprint\john.smith
tries to print.

Error:
Access Denied


Assignment 3 – Print Job Stuck in Queue
Problem
User prints document.

Queue shows:
Printing
for 20 minutes.
Nothing prints.

Assignment 4 – Print Spooler Keeps Stopping
Problem
Users cannot print.

Spooler service status:
Stopped
It starts and stops repeatedly.

Assignment 5 – Printer Shows Offline
Problem

Printer status:

Offline

Users cannot print.


Assignment 6 – Unable to Connect Using RDP
Problem

Administrator cannot connect to:
    PrintServer-VM
using Remote Desktop.

Assignment 7 – Domain User Cannot Login
Problem

User receives:
The trust relationship failed.


Assignment 8 – Group Policy Not Applying Printers
Problem
Users should automatically receive printers.
No printers appear.

Assignment 9 – Universal Print Connector Offline
Problem

Connector status:
Offline
Cloud printers unavailable.

Assignment 10 – Users Cannot Release Secure Jobs
Problem

Secure print jobs remain held.
Users authenticate, but jobs do not release.

Assignment 11 – Azure VM Costs Too High
Problem
Finance reports Azure costs doubled.


FINAL Q&A SESSION
What did you learn?
What was most challenging?
How would you deploy this in a company?


FINAL COURSE RECAP

Over 30 Days You Learned:

Azure VM Deployment

Windows Server Administration

Print Services

Printer Sharing

Active Directory

Users & Groups

Authentication

Cloud Printing

Universal Print Concepts

PrinterLogic Concepts

YSoft SafeQ Concepts

Secure Release Printing

Cost Tracking

Reporting

PowerShell Administration

SNMP Monitoring

WMI Monitoring

Troubleshooting

Enterprise Print Management








