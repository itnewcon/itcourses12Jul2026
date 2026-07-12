
We have learned:
    Learned Rule-Based Printing
    Configured Duplex Printing
    Restricted color printing
    Understood cost control policies
    Tested centralized print settings


Learning Objectives:
    Understand Print Quotas
    Learn usage limits in enterprise printing
    Understand quota-based cost control
    Learn how organization monitor printing usage
    Simulate print Quotas
    Understand enterprise print governance models

    Print quotas are very important in large organizations

What happens if employees print unlimited documents every day ?

A college has: 5000 students
200 printers
unlimited printing access
What happens?

Paper waste
Excessive printing
High toner usage
Increased operational cost
Queue overload

So organizations implement Print Quotas
    This limits how much users can print.

What is Print Quota ?
    a limit on how much a user or department can print
    Limiting the number of pages or print jobs users can print

    organizations control:
        How much users print
        How often users print
        Which printers users can use

Why organizations use print quotas
    Reduce printing costs
    prevent waste
    improve accountability
    control printer usage
    encourage responsible printing

enterprise exampe:
    students -> 100 pages / month
    HR department -> unlimited
    Finance -> 500 pages /month
    Guests -> 10 pages / day

If one employee prints 2000 color pages monthly, what happens to company cost?
Cost increases significantly

Enterprise Quota Types
Type
User Quota              100 pages / user
Department Quota        Finance 500 pages
Color Quota             50 color pages
Daily Quota             10 pages / day
Monthly Quota           1000 pages/month

Real Enterprise Proucts Supporting Quotas
    PrinterLogic
    YSoft SAFEQ
    Equitrac
    Ricoh Streamline NX

    Marketing: 200 color pages
    Finance: B & W Only
    Students: 50 pages Total

What happens when Quota Exceeds ?
    Block Printing
    Send Warning
    Notify Administrator
    Redirect to Another Printer

If quota is exceeded, should printing stop immediately?
    depends on organization policy

Enterprise Cost Example        
    100 eomployees
    each prints 500 pages/month
    Total: 50000 pages 

    if quota reduces usage by 40%
    30000 pages
    huge savings


How Quotas work:
    System tracks:
        User identity
        Number of pages
        Color usage
        Printer usage
    
    When limmit reached:
        Printing may stop
        Warning shown

Quotas and Authentication
    Quotas usually work together with:
        Active Directory
        User Authentication
        Department groups

    Example:
        User
        HR User     -  200 pages
        Student      - 50 pages
        Guests      - 10 pages

Quotas and Reporting
    Quota systems generate reports such as :
        User printing activity
        Department usage
        Color printing statistics
        Monthly cost reports

Windows Server limitation
    Windows Print Server alone has:
        Limited native quota functionality
                
    Enterprise quota management usually requires:
        Third-party print management tools

In our lab:
    We simulate quota logic
    We demonstrate policy-based control
    We explain enterprise workflow

Enterprise Benefits
    Benefit
    Cost Savings
    accountability
    Sustanability
    governance
            



Hands-On Practical

Simulate Quotas
Monitor usage

Lab Goal
    Create Quota Users
    Create Quota Groups
    Share printer
    Connect printer from client machine
    Track usage
    Simulate quota exceed conditions
    Monitor print jobs
    Generate usage logs

    This teaches the same concepts used in:
        PrinterLogic
        SAFEQ
        Equitrac
        Ricoh Streamline NX

Lab Requirements
    Domain Controller / Print Server
    Windows 11 Client VM
    AD Installed
    Microsoft Print to PDF
    Domain Joined Client

    Domain: company.local
    Print Server: PrintServerMS
    Client: Windows11-Client


Part 1 - Login To Print Server
    Open Azure Portal - portal.azure.com
    Go to: VM
    Create: PrintServerMS
    Connect: RDP
        Login: company\Administrator

Part 2 - Create Quota Groups
    press: Win Key  
    Search: Active Directory Users and Computers
    Open it
    Exapnd: company.local
    Open: Users

    Create First Group
        RC Users - New - Group
        G Name: StudentQuotaUsers
        G Scope: Global
        G Type: Security
        Click: Ok

    Create Second Group
        Name: FinanceQuotaUsers
        Click: OK
        Groups Created

Part 3 - Create Users
    RC: Users -> New -> User
        Create: student1
        Password: Welcome@123
        Uncheck: User must change password
        Finish

        Create: finance1
        Password: ?
        Finish

    users Created


Part 4 - Add Users to Groups
    open: student1
    Goto: Member of
    Click: Add
    Type: StudentQuotaUsers
    Click:  Check Names
            Ok
            Apply
    
    open: finance1
    Add: FinanceQuotaUsers
    Apply: Verify Group Membership

    Verify Group Membership
        Open PowerShell:
            > Get-ADUser student1 -Properties MemberOf

        You should see:
            StudentQuotaUsers

Part 5 - Share Printer
    Search: Print management
    Open: Navigate
        Print Servers
            Local Server
            Printers
        
        Find: Microsoft Print to PDF / Static IP Printer
        RC Printer Properties
        Sharing Tab - Share this Printer
        ShareName: QuotaPrinter
        Apply - Ok
        Printer Shared

Part 6 - Create Print Tracker File
    Open: Notepad
    Create: PrintUsageTracker.txt
    Save: C:\PrintTracking\
    Add: User | Pages Used | Remaining
    Save

Part 7 - Connect Client to Printer
    Windows11-Client
    Login: company\student1
    Win+R
    Type: \\PrintServerMS
    You should see: QuotaPrinter
    Double click: Open it
    Printer Details

    Connected.

Part 8 - Print Test Document

Part 9 - Update Quota Manually
    Print Server
    C:\PrintTracking\PrintUsageTracker.txt
    student1 | 1 | 9
    student1 | 3 | 7

Part 10 : Quota Exceeded
    student1 | 10 | 0

    Student prints again

    Quota Exceeded
    Printing Blocked 
    Admin Notification Sent

Part 11 - Enable Print Logging
    Search: Event Viewer
    Open:
    Navigate: Applications and Services Logs
        Microsoft
        Windows
        PrintService
    
    Right Click:
        Operational
    Choose:
        Enable Log
    
    Now print activity is logged

Part 12 - View Print Events
    Operational Logs

    Look for:
        Print Job Created
        Print Job Completed

Part 13 - PowerShell Monitoring
    Open Powershell
        Get-Printer

    Already shared.
            