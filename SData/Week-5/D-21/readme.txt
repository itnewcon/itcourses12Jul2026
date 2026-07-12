
Learned Print Reporting
Generated Reports
Exported CSV files
Understood print analytics
Learned usage monitoring concepts

Today we move into a very important monitoring technology used in enterprise environments.

SNMP Monitoring

Learning Objecives
    Understand SNMP fundamentals
    Learn how printers are monitored
    Understand SNMP architecture
    Enable SNMP on Windows Server
    Configure printer monitoring
    Verify printer status using SNMP
    Use PowerShell for monitoring

Imagine you manage 300 printers across multiple offices. Suddenly one printer
runs out of toner or goes offline. How will IT know ?

Do we check all printers manually ? no
enterprise use monitoring systems. one common technology is SNMP.




Part 1 - What is SNMP ?
    it stands for:
        Simple Network management protocol

    SNMP allows devices to:
        Send status
        Receive monitoring requests
        Report problems

    Common Devices Using SNMP
        printers    -   Yes
        Routers     -   Yes
        Switches    -   Yes
        Servers     -   Yes
        Firewalls   -   Yes


    Why use SNMP for printers ?
        Organizations monitor:
            Printer Online/Offline Status
            Paper Levels
            Toner Status
            Print Errors
            Usage statistics
            Device availability

    SNMP Components
        SNMP Manager    -   Monitoring System
        SNMP Agent      -   Device being monitored
        Community String    -   Authentication text
        OID             -   Object Identifier


    SNMP Versions
        SNMPv1  -   Basic
        SNMPv2c -   Faster
        SNMPv3  -   Secure

    Which version should enterprise prefer ? SNMPv3 secure
    security matters

What is SNMP ? used to:    
what are the devices that support SNMP ?
Why Printers use SNMP ?

    Managed Devices - The device being monitored
    SNMP Agent - Software running on device
        Agent collects information
            printer stores - toner level, status, errors

    SNMP Manger - Monitoring Software
        SolarWinds

        Printer -> SNMP Agent -> SNMP Manager -> Administrator

SNMP Ports:
    SNMP - 161 - Used for monitoring requests
    SNMP Traps  - 162 - Used for alerts
            Printer sends: "Paper Jam Detected"

    SNMP Trap ?
        Automatic Alert

        Printer runs out of toner
        instead of waiting for monitoring software to ask:
            printer immediately sends alert

            Toner low
            printer Offline
            Paper Jan
            Device reboot

        Information Retrieved from printers
            SNMP can retrieve:
                Printer name
                IP address
                Status
                Uptime
                Toner percentage
                Paper availability
                Error conditions

    Real Enterprise Example:
        500 printers
        withtout SNMP: users call helpdesk
        with SNMP: IT knows problems before user report them

                    


SNMP Monitoring
    Learning Goal
        Install SNMP service
        Configure SNMP Settings
        Enable Port 161
        Monitor printer status
        Test Monitoring Commands
        Simulate Printer Monitoring Without Physical Printer

Use: 
    Machine: PrintServerMS
    Login User: company\Administrator

Do everythong on PrintServerMS VM

Part 1 - Login to PrintServerMS
    connect to your VM using RDP
    Login:
        company\Administrator

Part 2 - Verify Machine Name
    Win 
    Type: CMD
    Type: hostname
    Expected: PrintServerMS

    If different:

    Stop and confirm you are on the server VM

Part 3 - Open Server Manager
    Win Key
    Type: Server Manager

Part 4 - Install SNMP Service
    Click: Manage
    Choose: Add Roles and Features
            Next

    Select: Role-based or feature-based installation
    Click: Next
    Select Server: PrintServerMS
    Click: Next

    You will see: Server Roles
                    Next

    Now you are in: Features
    Scroll slowly:
        Find: SNMP Service
              Check it: SNMP Service
              Click: Add Features

              Enable: SNMP WMI Provider
              Click: Next
        Click: Install
        Installation may take a few minutes
        When complete: Close
          

Part 5 - Verify SNMP Installed
    Open: PowerShell
    Run: Get-Service SNMP
         Running
    If you see: Stopped
        Run: Start-Service SNMP

    Check Again:
        Get-Service SNMP

Part 6 - Open SNMP Configuration
    Win + R
    Type: services.msc
    Scrolldown: Find: SNMP Service (double click)

Part 7 - Configure Community String
    Security Tab
    Look for:   Accepted Community Names
    Click: Add
    Type: Public
    Permission: Read Only
    Click: Add

Part 8 - Allow Hosts
    Still inside Security Tab
    Find:
        Accept SNMP packets from these hosts
        Choose: Accept SNMP packets fron any host
        Apply - Ok

Part 9 - Restart SNMP Service
    Open PowerShell
    Run: Restart-Service SNMP
    Verify: Get-Service SNMP
            Running

Part 10 - Verify SNMP Port 161
    Open CMD
    Run: netstat -an | find "161"
    UDP 0.0.0.0:161

    This means SNMP listens on: 161    


Part 11 - Create Firewall Rule
    Open PowerShell as Administrator
    Run: New-NetFirewallRule -DisplayName "Allow SNMP" -Direction Inbound -Protocol UDP 
        -LocalPort 161 -Action Allow

        Ok

Part 12 - Verify Firewall Rule
    Run: Get-NetFirewallRule -DisplayName "Allow SNMP"
    Should show: Enabled = True

Part 13 - Verify Printer Exists
    Open: Print Management
    Navigate:
        Print Servers
            PrintServerMS
            Printers
        
        Confrim: Microsoft Print to PDF

Part 14 - Monitor Printer Using PowerShell
    Open PowerShell
    Run: Get-Printer
         Expected: Printer List Appears
    Run: Get-Printer | Select Name, PrinterStatus    
         Microsoft Print to PDF  Normal


Part 15 - Monitor Print Queue
    Run: Get-PrintJob
        Show: Current print jobs

    
    So simulate failure:
        Stop Spooler:
            Stop-Service Spooler

        Verify: Get-Service Spooler
            Expected: Stopped

    What should monitoring detect ?
        Printing unavailable


    Start Spooler Again
        Start-Service Spooler

Part 16 - Event Viewer Monitoring
    Search: Event Viewer
    Open
    Go to: Applications and Services logs
        Microsoft
        Windows
        PrintService
        Operational

    Look for:
        Printer Warnings
        Errors
        Status events


You now configured:
    SNMP Service
    Community String
    Port 161
    Firewall Rules
    Printer Monitoring
    Queue Monitoring
    Failure Simulation
    Event Monitoring


1. What does SNMP stand for?
A. Server Network Monitoring Protocol
B. Simple Network Management Protocol
C. Secure Network Management Program
D. System Network Monitoring Process

2. SNMP is mainly used for:
A. Video editing
B. Monitoring network devices
C. Gaming
D. Software development

3. Which port does SNMP commonly use?
A. 80
B. 21
C. 161
D. 3389

4. SNMP communication primarily uses:
A. TCP
B. UDP
C. FTP
D. SMTP

5. Which device commonly supports SNMP?
A. Printers
B. Routers
C. Switches
D. All of the Above

6. Which SNMP version is considered most secure?
A. SNMPv1
B. SNMPv2c
C. SNMPv3
D. SNMPv0

7. What is an SNMP Community String?
A. Password-like identifier
B. Printer model
C. Driver package
D. DNS entry

8. Which community string is commonly used in labs?
A. secure123
B. admin
C. public
D. printer

9. What does an SNMP Agent do?
A. Monitors devices
B. Runs antivirus
C. Acts as monitored device software
D. Creates printers

10. What is an SNMP Manager?
A. Device being monitored
B. Monitoring system
C. Firewall
D. Printer driver

11. Which Windows feature installs SNMP monitoring support?
A. DHCP
B. SNMP Service
C. Hyper-V
D. IIS

12. Which optional component helps integrate SNMP with management tools?
A. SNMP WMI Provider
B. Telnet Client
C. RSAT DNS
D. FTP Server

13. Which command checks SNMP service status?
A.
Get-Service SNMP

B.
Check-SNMP

C.
Show-SNMP

D.
Get-SNMP

14. Which tool opens Windows services?
A.
services.msc

B.
taskmgr

C.
regedit

D.
perfmon

15. Which PowerShell command restarts SNMP?
A.
Restart-Service SNMP

B.
SNMP-Restart

C.
Restart-SNMP

D.
Start-SNMP

16. What is an OID?
A. Printer cable
B. Object Identifier
C. Operating ID
D. Output Interface Driver

17. Which service handles print jobs?
A. DNS
B. DHCP
C. Spooler
D. WINS

18. Which command shows printer information?
A.
Get-Printer

B.
Show-Printer

C.
Printer-List

D.
Get-Devices

19. Which command shows print jobs?
A.
Get-PrintJob

B.
Get-Jobs

C.
Show-Print

D.
List-Queue

20. If SNMP is listening properly, port 161 should appear in:
A. Paint
B. Event Viewer
C. netstat output
D. Excel

21. Which command verifies listening ports?
A.
netstat -an

B.
show ports

C.
ping

D.
route print

22. Which firewall protocol should be allowed for SNMP?
A. TCP 80
B. UDP 161
C. TCP 443
D. UDP 53

23. Which command creates a firewall rule?
A.
New-NetFirewallRule

B.
Create-Rule

C.
Add-Port

D.
Firewall-Create

24. Where can printer logs be viewed?
A. Word
B. Event Viewer
C. Registry only
D. Excel

25. Which Event Viewer path contains print logs?
A.
PrintService → Operational

B.
Security Logs

C.
DNS Logs

D.
System32

26. Stopping the Spooler service simulates:

A. Network upgrade
B. Printer outage
C. DNS issue
D. User login

27. Which command stops spooler?
A.
Stop-Service Spooler

B.
Disable-Spooler

C.
Kill-Spooler

D.
Close-Spooler

28. Which command starts spooler again?
A.
Start-Service Spooler

B.
Enable-Spooler

C.
Launch-Spooler

D.
Open-Spooler

29. SNMP monitoring helps organizations with:
A. Proactive monitoring
B. Faster troubleshooting
C. Device visibility
D. All of the Above

30. Why monitor printers?
A. Detect failures
B. Track usage
C. Improve uptime
D. All of the Above

















✅ ANSWERS (ALL TOGETHER)
Question	Answer
1	B
2	B
3	C
4	B
5	D
6	C
7	A
8	C
9	C
10	B
11	B
12	A
13	A
14	A
15	A
16	B
17	C
18	A
19	A
20	C
21	A
22	B
23	A
24	B
25	A
26	B
27	A
28	A
29	D
30	D    