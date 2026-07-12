Cloud Printing Basics
Topic: Hybrid vs Cloud Printing


10 years ago, where were company print servers located ?
    Inside office

    Companies had physical printe servers
    Physical Active Directory Servers
    Physical storage
    Physical printers

    Everything was inside the office

    Today?
        Many companies have:
            Azure
            Microsoft 365
            Cloud applications
            Remote employees
            Work from home users

        So printing also had to evolve.

    If employee is wokring from home in Pune and company printer is in Mumbai office,
    can cloud printing help ? Yes
    That is why cloud printing exists

Let's quickly recap what we completed previously:
    AD setup
    Users and Groups
    Printer authentication
    Printer migration
    migration validation testing

    Until now, our printing environment mostly worked inside local or hybrid 
    enterprise networks.

    Today we move into:
        Cloud Printing Basics

Learning Objectives
    Understand cloud printing concepts
    Learn hybrid vs cloud printing
    Understand modern enterprise printing models
    Learn how remote printing works
    Setup cloud print simulation
    Understand future enterprise print architecture

    Cloud printing is now one of the most important enterprise printing technologies
    Cloud printing allows users to:
        Print remotely
        Print from any location
        Use internet-based printing service


What is Traditional Printing ?
    User PC -> Print Server -> Printer

    In Traditional printing:
        Print Server sits inside office
        Users connect through LAN
        Printer resides in office

    This is called On-Premise Printing

What is Cloud Printing ?
    User Laptop -> Internet -> Cloud Print Service -> Printer

    In cloud printing:
        Print jobs travel through cloud
        Users can print from: 
            home
            office
            another city
            another country

            employee in pune -> Azure Cloud -> Office Printer in Mumbai

        What advantage does this provide ?
            Remote Printing
            Easy Management
            Less inrastructure

    What is Hybrid Printing ?
        Most companies cannot move everything to cloud immediately

        So they use:
            Office print server -> Cloud printing 

            This is called Hybrid Printing

            Example:
                Office Users -> Windows Print Server -> Remote users -> Cloud Printing

                Both work together


    Hybrid vs Cloud
                            Hybrid     Cloud
    Local print server      Y          N
    Cloud Service           Y          Y
    Remote Printing         Limited    Excellent
    cost                    Medium     Lower
    Scalability             Medium      High
    Maintenance             Higher      Lower        


Why cloud printing Becam Popular
    Major reasons:
        Remote work
        Work-from-home culture
        Hybrid offices
        Cloud adoption
        Reduced infrastructure management

What is Hybrid Printing ?
    combination of:
        On-premises printing and cloud printing

        Both environments work together        

What is Pure Cloud Printing ?   
    Printing fully managed through cloud platform
    no traditional print server required.

Cloud printing workflow
    User device -> Cloud Service -> Printer
    Employee working from home:
        sends print request via internet
        cloud service processes job
        office printer prints document


Challenges of Cloud Printing
    Internet Dependency - Requires connectivity
    Security concerns   - Data protection important
    Subscription cost   - Cloud licensing
    Legacy Compatibility - Older printers may struggle

Common Cloud Printing Platform
    Microsoft Universal Print
    PrinterLogic
    YSoft SAFEQ
    Equitrac

Example:
    A multinational company has:
        Employees in India
        Emplyees in USA
        Employees working remotely

        Cloud printing allows centralized management across all locations


        
Hands-On-Practical

Cloud Printing Simulation Using Azure

Lab Objectives
    1. Create a Cloud Print Server VM
    2. Create a Windows 11 Client VM
    3. Configure a Cloud Printer
    4. Share the Printer
    5. Connect Client to Printer
    6. Print a Test Document
    7. Monitor Print Queue
    8. Understand how Cloud Printing works

    We will use Microsoft Print to PDf
    This will behave like our cloud printer

LAB Architecture    
    Windows 11 Client
        Azure Cloud Print Server
            Microsoft Print to PDf


Part 1 - Login to Azure
    Open browser, navigate to https://portal.azure.com
    You should see Azure Home Page

Part 2 - Create Resource Group
    Search: Resource Groups
    Click: + Create
    Enter: Resource Group Name: PrintLab-RG
    Region: US WEST
    Click: Review + Create
    Click: Create

    Resource Group Created.

    What is Resource Group ?
        Container for Azure Resources

Part 3 - Create Cloud Print Server  
    Search: Virtual Machines
    Click: +Create
    Choose: Azure Virtual Machine
    Basic Tab:
        Resource Group: PrintLab-RG
        VM Name: CLOUD-PRINT-SERVER
        Region: 
        Image: Windows Server 2025 Datacenter
        Click: See all sizes
            Standard B2s

    Adminstrator Account:
        Username: cloudadmin
        Password: Cloud@12345
        Inbound Ports: 
            Select: Allow selected Ports
            Tick: RDP (3389)

        Click: Review + Create
        Click: Create
            wait for 5 mins
            Cloud Print Server Created

Part 4 - Connect to Cloud Print Server
    Open VM
    Click Connect
    Choose RDP
    Download RDP File
    Open downloaded file
    Click: Connect
    Enter: cloudadmin   
    Password ?
    Ok

    Windows server desktop opens

    What is RDP ?
        Remote Desktop Protocol

Part 5 - Verify Microsoft Print to PDf
    Inside VM
        Widnows+I
        Bluetoo&Devices
        Open:Printers&Scanners
        If Present
            Continue

        if not present
            Open Control Panel
            Open Programs
            Click: Turn Windows Features On or OFf
            Enable: Microsoft Print to PDf
            Click: OK

Part 6 - Share Cloud Printer
    Open Control Panel
        Open Devices Printers
            RC on M P 2 PDF
            Select: Printer Properties
                Sharing Tab
                    tick: Share this printer
                    Share Name: CloudPrinter
                    Click: Apply
                    Click: Ok
                Printer Shared

    Can other users now access this printer ? Yes                        

Part 7 - Create Windows 11 Client VM
    Return to Azure Portal
    Create another VM
    VM Name: Windows11-Client
    Image:  Windows 11 Pro
    Size: Standard B2s
    Username: student1
    Password: Create Password
    Enable: RDP
    Click: Create
    Wait for deployment

    Client VM Created

Part 8 - Connect to Client VM
    Open: Windows11-Client
    Connect via RDP
    Login using: student1
    Windows 11 Opens

Part 9 - Connect to Cloud Printer
    Press:
        Windows + R
    Type:
        \\CLOUD-PRINT-SERVER
        Press Enter
    
Possible issue
    \\<Private-IP-Of-Server
    \\10.0.0.4

    CloudPrinter

    dbl click: CloudPrinter
    Windows installs printer
    wait

    Printer Connected

    Note: Windows automatically downloads shared printer configuration

Part 10 - Test Cloud Printing
    Notepad - Type - Print - CloudPrinter - Print - CloudTest.pdf
    Cloud Printing Successful.

Part 11 - Monitor Print Queue
    Return to Cloud-print-server
    Open: Devices and printers
    DblClick: CloudPrinter
    Print Job Appears in queue

    Queue working









1. What is cloud printing?

A. Printing without paper
B. Printing through cloud services over a network
C. Printing using Bluetooth only
D. Printing using USB only

2. In cloud printing, print jobs travel through:

A. GPU
B. Cloud infrastructure
C. BIOS
D. RAM

3. Which Microsoft service provides cloud printing?

A. Microsoft Defender
B. Microsoft Universal Print
C. Microsoft Paint
D. Microsoft Teams

4. What is hybrid printing?

A. Physical printing only
B. Cloud printing only
C. Combination of on-premise and cloud printing
D. Mobile printing only

5. Which environment contains both local and cloud printing?

A. Traditional
B. Hybrid
C. Offline
D. Standalone

6. Which Azure resource hosted our print server?

A. Azure SQL
B. Azure Virtual Machine
C. Azure Blob
D. Azure Functions

7. Which virtual printer was used in our lab?

A. HP LaserJet
B. Canon MFP
C. Microsoft Print to PDF
D. Epson L3150

8. What protocol was used to connect remotely to Azure VM?

A. FTP
B. SMTP
C. RDP
D. SNMP

9. RDP stands for:

A. Remote Driver Port
B. Remote Desktop Protocol
C. Remote Data Printer
D. Routing Device Process

10. Why is Microsoft Print to PDF useful in training labs?

A. Requires physical printer
B. Free and hardware-independent
C. Requires Canon printer
D. Requires USB connection

11. Which VM acted as the cloud print server?

A. Windows11-Client
B. CLOUD-PRINT-SERVER
C. Azure SQL
D. Domain Controller

12. Which VM acted as the user workstation?

A. Windows11-Client
B. Print Server
C. SQL Server
D. Storage Account

13. Which printer sharing option was enabled?

A. Share this printer
B. Enable SNMP
C. Enable WMI
D. Enable LDAP

14. Where is printer sharing configured?

A. BIOS
B. Printer Properties
C. Task Manager
D. Event Viewer

15. Which tab contains printer sharing settings?

A. Security
B. Advanced
C. Sharing
D. Ports

16. What happens when a client connects to a shared printer?

A. Server shuts down
B. Printer becomes available to the client
C. Driver gets deleted
D. VM restarts

17. Which Windows shortcut opens the Run dialog?

A. Windows + E
B. Windows + R
C. Windows + P
D. Windows + D

18. Which command accesses a shared printer server?

A. ping server
B. \ServerName
C. ipconfig
D. netstat

19. What is the purpose of a print queue?

A. Store videos
B. Manage print jobs
C. Manage passwords
D. Manage storage

20. Which service manages print jobs?

A. DHCP
B. DNS
C. Print Spooler
D. IIS

21. Which PowerShell command restarts the spooler?

A. Restart-VM
B. Restart-Service Spooler
C. Start-Print
D. Reset-Printer

22. What does a stuck print queue usually indicate?

A. Printing issue
B. GPU issue
C. Browser issue
D. Mouse issue

23. Which technology allows employees to print from home?

A. Cloud Printing
B. USB Printing
C. Local Printing
D. Parallel Port Printing

24. Which cloud printing benefit supports remote workers?

A. Accessibility from anywhere
B. Bigger monitors
C. Faster keyboards
D. Better speakers

25. Which enterprise products support cloud printing concepts?

A. PrinterLogic
B. SAFEQ
C. Equitrac
D. All of the above

26. Which Azure component provides compute resources?

A. Virtual Machine
B. Blob Container
C. Resource Group
D. DNS Zone

27. Which printer state indicates everything is working correctly?

A. Offline
B. Error
C. Ready
D. Paused

28. What is a major advantage of cloud printing?

A. Centralized management
B. Larger hard disk
C. Better monitor resolution
D. More RAM

29. Which architecture was simulated in the lab?

A. Client → Cloud Print Server → Printer
B. Client → GPU → Printer
C. Browser → Printer
D. SQL → Printer

30. Cloud printing helps organizations:

A. Reduce infrastructure complexity
B. Improve scalability
C. Support remote users
D. All of the above
















Method 3 — Manually Add Printer

If feature is enabled but printer still missing:

Open:
    Control Panel
        → Devices and Printers
        → Add Printer

Then select:
    The printer that I want isn't listed
Choose:
    Add a local printer with manual settings
Port:
    Select:
        PORTPROMPT: (Local Port)
Manufacturer:
    Microsoft
Printer:
    Microsoft Print To PDF

Click Next and finish setup.


Verify Feature Is Installed
Get-WindowsOptionalFeature -Online | Where-Object FeatureName -like "*PrintToPDF*"

If Disabled, Enable It
    Run:
    Enable-WindowsOptionalFeature -Online -FeatureName Printing-PrintToPDFServices-Features -All

    Restart VM:
    Restart-Computer