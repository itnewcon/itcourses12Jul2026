
Learned Print Quotas
Simulated usage limits
Understood print governance
Controlled user printing access
Learned enterprise quota concepts

Print Reporting and Analytics

Learning Objectives
    Understand Print Reporting
    Learn print analytics concepts
    Understand print usage tracking
    Generate basic print reports
    Export report data to CSV
    Understand enterprise reporting workflow

    Reporting is critical for monitoring, auditing and cost control

Topic Introduction
    How do organizations know:
        Who printed?
        How many page were printed ?
        Which department prints most ?
        How much printing costs ?

    Print Reporting and Analytics
        organizations monitor printing activity using reports and analytics

What is Print Analytics ?
    Print Analytics means:
        Collecting
        Monitoring
        Analyzing
        Reporting

        print usage data.

Why organizations need reporting ?
    Cost Reduction  - reduce expenses
    Security    -   Track misuse
    Compliance  -   Maintain Records
    User Monitoring -   Analyze usage
    Capacity Planning   -   Add/ remove printers

Real enterprise scenario:
    Marketing:
        5000 pages/month

    Finance:
        12000 pages/month
    
    HR: 
        300 pages/month

    Which department should be Optimized first ?
    Marketing

What is Print Recording ?
    Collecting and analyzing printing activity data

        Organizations Track:
            Users
            Printers
            Pages
            Color Usage
            Print Volume

Why Reporting is important 
    Organizations use reporting for:
        Cost control
        Usage Monitoring
        Security auditing
        Compliance
        Capacity Planning

What is Print Analytics ?
    Analyzing print data to understand trends and usage patterns

    Most Active Printer
    Heavy printing users
    Color printing trends
    monthly printing cost


Commor Report Types

    User Report -  pages printed by users
    Printer report - usage per printer
    Department report - HR vs Finance usage
    Color Usage Report  -  Color print tracking
    Error report - Failed jobs


What Data is Tracked ?
    enterprise print systems track:
        username
        printer name
        document name
        pages printed
        print time
        color/ B&W usage

Reporting 
    In regulated industries:
        printing activiy may be audited
        confidential printing monitored
        reports support compliance requirements

Reporting and Cost Optimization
    Reports help organizations
        Reduce waste
        Identify overuse
        Optimize printers
        Reduce toner/paper costs

    Enterprise Reporting Tools
        PaperCut
        Equitrac
        YSoft SafeQ
        PrinterLogic
        Windows Event Viewer
        PowerShell
        Excel reports

Common Analytics Metrics

    Metrics 
    Total Pages         1000
    Color Pages         250
    Duplex usage        70%
    User Usage          student 1 = 45 pages
    Department Usage    Finance=500 pages

Types of Reports
    User Reports
        student1 = 500 pages
        student2 = 200 page

    Department Reports
        Marketing = 5000 pages
        Finance = 2000 pages

    Printer Reports
        QuotaPrinter = 1000 jobs

    Cost Reports
        Total Cost = 1200


If a user prints 300 color pages daily, what should happen ?
    Investigation
    Restrictions
    Quota review

Now we will create reports like enterprise administration do.    


CSV Means: Comma-Separated Values
    CSV files are  commonly used for:
        Reports
        Excel analysis
        Data import/export

    CSV Data
        Username,Printer,Pages
        john.smith,HR-Printer,10
        mary.jones,Office-Printer,25


Hands-On Practical

Goal of this lab:
    Create print usage data manually
    Save data in CSV format
    Import CSV into PowerShell
    Generate reports
    Export reports into new CSV files
    Open reports in Excel
    Create cost analysis reports
    Use Event Viewer logs

Lab Environment
    Use:
        PrintServerMS (Server Machine)

    Login as:
        company\Administrator

    We do reporting from the server machine, because:
        Server hosts printers
        Server collects logs
        Server stores reports


Part 1 - Login to PrintServerMS
    Connect to: PrintServerMS VM using RDP

Part 2 - Create Folder for Reports
    Open:
        File Explorer
        This PC
        C:\

        New Folder - PrintReports
        C:\PrintReports

Part 3 - Create Sample Print Data File
    Press: Windows Key
    Type: Notepad
    Open Notepad

    Copy to file:
    User,Department,Pages,ColorPages,Printer
    student1,Students,20,5,QuotaPrinter
    student2,Students,15,2,QuotaPrinter
    finance1,Finance,50,0,QuotaPrinter
    marketing1,Marketing,80,30,QuotaPrinter
    student1,Students,10,0,QuotaPrinter
    finance1,Finance,25,0,QuotaPrinter            

    Save it to the same location: C:\PrintReports
    PrintUsage.csv  
    Save as type: All Files *.*

    Encoding: UTF-8
    Save

Part 4 - Verify CSV File
    Open: C:\PrintReports
    Double Click: PrintUsage.csv
    Excel should open automatically
    if not:
    Right click:    Open With -> Excel

    You should see rows and columns

Part 5 - Open PowerShell
    Run as Administrator

Part 6 - Import CSV Data
    Run: Import-CSV C:\PrintReports\PrintUsage.csv
    User       Department   Pages
    student1   Students     20
    finance1   Finance      50    

    This confirms CSV import works

Part 7 - Generate Total Pages Report
    Run: 
        $data = Import-CSV C:\PrintReports\PrintUsage.csv
        $data | Measure-Object Pages -Sum

    Look for: Sum
    This gies total pages

Part 8 - User-Based Report
    Run: $data | Group-Object User | Select Name, Count

    student1 - 2
    finance1 - 2
    marketing1 - 1

Part 9 - Export User Report CSV
    Run:
        $data | Group-Object User | Select Name, Count | Export-Csv C:\PrintReports\UserRport.csv -NoTypeInformation

    Open:
        C:\PrintReports

        Verify file exists
            UserReport.csv

        
Part 10 - Department Report
    Run: $data | Group-Object Department | Select Name, Count | Export-CSV C:\PrintReports\DepartmentReport.csv -NoTypeInformation

    Open: DepartmentReport.csv
    Verify Data


Part 11 - Cost Analysis Report
    Assume 0.50 per page inr

    Run:
        $data | ForEach-Object {
            $cost = [int]$_.Pages * 0.5
            [PSCustomObject]@{
                User=$_.User
                Pages=$_.Pages
                Cost=$cost
            }
        } | Export-Csv C:\PrintReports\CostReport.csv -NoTypeInformation

        Open: CostReport.csv

        You should see:
            student 20  10
            finance1 50  25

Part 12 - Sort Heavy Print Users
    Run: $data | Sort-Object Pages -Descending

    Highest Users appears first
    who printed moste pages ?


Part 13 - View Print Logs
    Win keys

    Search: Event Viewer

    Navigate: Applications and Services logs
     Microsoft -> Windows -> PrintService -> Operational

     if logs empty:
         RC -> Operational 
         Choose: Enable Log


Part 14 - Export Event Logs
    RC Operational 
    CLick: Save All Events As
    Save: C:\PrintReports\PrintLogs.evtx


Part 15 - Verify All generated files
    Open: C:\PrintReports
    You should see:
        PrintUsage.csv
        UserReport.csv
        DepartmentReport.csv
        CostReport.csv
        PrintLogs.evtx


You now created:
    CSV Dataset
    User Report
    Department report
    Cost report
    Event log report
    Analytics Workflow

This is the same workflow used in enterprise environments before moving into dedicated reporting platoforms            