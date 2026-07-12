Device Monitoring Tools

Learned WMI Monitoring
Monitored Printer health
Used PowerShell to retrieve printer information
Checked printer status
Monitored print jobs
Verified Spooler service

Enterprise operations topic: Device Monitoring Tools

This is where Enterprise IT teams monitor hundreds or even thousands of devices from a 
central dashboard

Learning Objectives
    Understand fleet monitoring
    Learn Enterprise monitoring concepts
    Understand centralized monitoring
    Learn common monitoring tools
    Monitor printers, servers and devices
    Perform monitoring simulation
    Understand Enterprise monitoring workflows
    Use PowerShell for monitoring
    Create simple monitoring dashboards using CSV reports

Imagine company has 300 printers across multiple branches, will you manually check
every printer daily ?

How would you know if printer45 goes offline at midnight ?
    Need Monitoring
    Enterprise use device monitoring tools for fleet monitoring

    These tools automatically:
        Check device status
        Detect failures
        generate alerts
        create reports
        help administrators respond quickly

What is Device Monitoring ?
    continuously checking device health and availability

    monitoring tools answer questions like:
        is printer online ?
        is toner low ?
        is server healthy ?
        is disk full ?
        is CPU overloaded ?
        is network available ?

What is Fleet Monitoring ?
    Monitoring multiple devices centrally

    Examples:
        printers - 500
        servers - 100
        routers - 50
        PCs - 200
        Switches - 150

    All monitored centrally.

Why monitoring is important ?
    without monitoring:
        problems discovered after user complaints

    with monitoring:
        problems detected automatically
        faster resolution
        reduced downtime
        better user experience

    Why Organizations use fleet monitoring
    Device failures - Early detection
    Printer outages - faster fixes
    toner shortage - alerts
    queue problems - visibility
    large environments - central control

Monitoring Architecture
    Device
        Monitoring Agent
            Monitoring Server
                Dashboard / Reports

Common Monitoring Metrics
    online/offline  -   available
    Queue Size - 10 jobs
    Status - idle
    Usage - 200 pages
    Errors - Paper Jam

What can be monitored ?
    For printers:
        toner levels
        paper levels
        Errors
        online/offline
        print queues
        Usage statistics

    For servers:
        CPU
        Memory
        Disk
        Services
        Network

    For network devices:
        Bandwidth
        Uptime
        Port status
        Connectivity

Monitoring methods
    Several technologies are used
        SNMP
            MOnitors:
                Printers, Swtiches, Routers, Firewalls

        WMI
            Monitors:
                Windows Servers
                Windows Clients
                Printers

 Common Monitoring Tools
    PowerShell  -   Monitoring
    Event Viewer  -  Logs
    WMI -   Device Health
    SNMP -  Device Status
    CSV Reports -   Reporting

What happens if monitoring is absent ?
    Long downtime
    Slow troubleshooting
    User complaints


Agent-Based Monitoring
    Small Software installed on devices
    Provides detailed information

Agentless Monitoring
    No Software Installation
    Uses:
        SNMP
        WMI
        APIs

Popular Monitoring Tools
    PRTG Network Monitor
    SolarWinds
    Microsoft System Center Operations Manager

Monitoring Dashboard
    Most tools provide dashboards

    Example:
        printer     status  dashboard
        printer-01  Online
        printer-02  Toner Low
        printer-03  Paper Jam

    administrators immdediately identify issues

Alerts and Notifications
    monitoring tools generate alerts
        printer offline
        toner low
        paper empty
        print queue stuck
        device unreachable

    alerts may be sent via:
        email
        sms
        dashboard
        ticketing systems

Reporting and Analytics
    monitoring tools generate reports:
        uptime reports
        downtime reports
        device usage
        capacity planning
        trend analysis

A bank has:
    1500 printers
    300 branches

    monitoring platform continuously checks:
        Device availability
        Toner levels
        Network Connectivity
        Printer errors

        IT team sees everything from one dashboard.

Benefits of device monitoring               
    Faster troubleshooting
    Reduced Downtime
    Better User experience
    Centralized Management
    Predictive mainenance
    Improved operational efficiency

Hands-On Practical

Lab Goal
    We do not have:
        300 printers
        Enterprise tools
        Physical printer fleet

    So we simulate monitoring using:
        Multiple Logical Printers
        PowerShell
        CSV reports
        Print Queues

    Perform all steps on:
        PrintServerMS
    
    Login:
        company\Adminstrator

Part 1 - Login to PrintServerMS
    Connect using RDP
    wait for desktop

Part 2 - Create Monitoring Folder
    Open: File Explorer
    Go: C:\FleetMonitoring

Part 3 - Verify Existing Printers
    Open PowerShell as Administrator
    Run: Get-Printer
         Observer Printers
        
        How many printers exists currently ?

Part 4 - Create Simulation Dataset
    Open Notepad
    PrinterName,Status,QueueJobs,PagesPrinted
    Printer01,Online,0,120
    Printer02,Online,3,240
    Printer03,Offline,0,0
    Printer04,Error,5,400
    Printer05,Online,1,150        

    C:\FleetMonitoring\PrinterFleet.csv
    Type: All Files


Part 5 - Verify CSV
    Run: Import-Csv C:\FleetMonitoring\PrinterFleet.csv
    Data should display

Part 6 - Monitor Offline Devices
    Run: Import-Csv C:\FleetMonitoring\PrinterFleet.csv | Where-Object {$_.Status -eq "Offline"}    
    Expected: Printer03

Part 7 - Find Devices With Errors
    Run: Import-Csv C:\FleetMonitoring\PrintFleet.csv | Where-Object {$_.Status -eq "Error"}  
    Expected: Printer04

Part 8 - Find Heavy Queue Devices  
    Run: Import-Csv C:\FleetMonitoring\PrintFleet.csv | Sort-Object QueueJobs -Descending
    Which printer has highest queue ?

Part 9 - Monitor High Usage Printers
    Run: Import-Csv C:\FleetMonitoring\PrintFleet.csv | Sort-Object PagesPrinted -Descending
    Highest Page printer appears first

Part 10 - Create monitoring report
    Run: Import-Csv C:\FleetMonitoring\PrintFleet.csv | Export-Csv C:\FleetMonitoring\FleetReport.csv -NoTypeInformation
    Verfiy: FleetReport.csv exists

Part 11 - Create health summary
    Run: $data = Import-Csv C:\FleetMonitoring\PrinterFleet.csv
         $data | Group_Object Status

    Observer:
        Online
        Offline
        Error

Part 12 - Monitor Real Printers
    Run: Get-Printer | Select Name, PrinterStatus
    Observe status

Part 13 - Monitor Queue
    Run: Get-PrintJob
    Observer print jobs

Part 14 - Simulate Failure
    Stop Spooler:
        Stop-Service Spooler

    Check:
        Get-Service Spooler

        Expected: Stopped

    What should monitoring detect ? 
    Expected: Service Failure

    Restart: Start-Service Spooler

Part 15 - Event Viewer Monitoring
    Open: Event Viewer
    Go: Applications and Services Logs
        Microsoft
        Windows
        PrintService
        Operational

    Review:
        Warnings
        Errors
        Events

Summary  :
Fleet Monitoring
Device Monitoring Concepts
CSV-Based Monitoring Simulation
Offline Detection
Queue Monitoring
Printer Health Monitoring
Reporting
Failure Simulation
