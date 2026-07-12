Windows 11 Client Setup

We learned  print Troubleshooting
Restarted spooler service
Cleared stuck jobs
Fixed queue issues

Today we move into:
    Client-Server Printing

Learning Objectives
    Understand client-server printing architecture
    Learn how client systems connect to print servers
    Create Windows 11 VM in Azure
    Connect Windows 11 client to server
    Understand centralized enterprise printing

    This is how printing works in most companies    


Topic Introduction
    In an office with 500 employees, should every user install printers individually ?
    No, that would be difficult to manage

    Instead:
        One central print server manages printers
        Client computers connect to server

    This is called: Client server printing
    Usually priners are centrally managed using print servers.


What is Client-Server printing ?
    A centralized print server manages printers for multiple client systems.

    In enterprise environments:
        Windows Server acts as a Print Server
        User machines act as Clients

    Windows 11 Client

    Print Server

    Printer

    Client sends print request -> Server manages queue -> Printer processes job


    Client : User computer with  Windows 11
    Server : Windows Server managing printer

    Benefits: centralized management
    Easier driver management
    Better security
    Easier Troubleshooting


Why enterprises Use print servers
    500 employees
    50 printers

    Without print server: Each user installs printers manually
    With Print Server:
        Central Management
        Users connect easily
        Derivers distributed automatically

    When user prints:
        Client sends print request        
        Print server receives job
        Spooler processes job
        Printer prints document

Shared Printers
    In enterprises:
        Printers are usually: Shared

    Multiple users can access same printer

Why Windows 11 Client VM ?
    why we need a separate client machine ?

    We create windows 11 VM because:
        We need a separate client machine
        This helps simulate:
            Real enterprise environment
            client-server communication

Components in Enterprise Printing

    Window Server   - Print Server
    Window 11 VM    - Client 
    Printer         - Output Device
    driver          - Communication

Why enterprises prefers centralized print servers ?
    Easy Management
    Security
    Cost Control

Print Sharing Concept
    printers installed on server can be shared to clients

    Share Name:
        \\PRINT-SERVER\OfficePrinter


Athentication in Printing
    In enterprise, users may require:
        AD authentication
        LDAP authentication
        Access permissions

Enterprise Flow
    User -> Windows 11 VM -> Print Server -> Queue -> Printer


Hands-On Lab - Windows 11 Client Setup

LAB Objectives
    Create Windows 11 VM in Azure
    Connect to VM using Remote Desktop
    Connect Windows 11 machine to Print Server
    Access shared printer
    Print test document

Azure Account - YES
Windows Print Server VM - Already created


Lab Architecture
    your laptop -> (RDP) Windows 11 VM -> (Network) Windows Print Server -> Printer


Step 1 - Open Azure Portal
    http://portal.azure.com

Step 2 -Create Windows 11 VM
    Type: Virtual Machines (in search box)
    Click: Virtual Machines

Step 3 - Create VM
    Click: +Create
    Click: Azure Virtual Machine

Step 4 - Basic Tab Configuration
    Resource Group
        PrintLab-RG

    If not available
        Click: Create New
        Type: PrintLab-RG
        Click Ok        


Step 5 - Virtual Machine Name
    Type: WIN11-CLIENT-Naveen

Step 6 - Region
    Choose: East US

Step 7 - Availability Options
    Leave Default

Step 8 - Security Type
    leave default: trusted launch virtual machines

Step 9 - Select Image
    Click dropdown:  Image
    Select : Windows 11 Pro

Step 10 - Select VM Size
    Click: See all sizes
    Select: Standard b2s v3
    Click: Select

Step 11 - Create Username
    studentadmin

Step 12 - Create Password
    Create secure password
        studentadmin@123456

Step 13 - Confirm Password

Step 14 - Public Inbound Ports
    Allow selected 
        RDP
    
Step 15 - Licensing
    Leave Default

Step 16 - Disks
    Click Disks

    Leave Default: Premium SSD
    Next : Networking

Netorking Tab

Step 17 - Virtual Network
    Leave Default

Step 18 - Public IP
    Leave Default

Step 19 - NIC Network Security Group
    Leave Default Basic

Step 20 - Public Inbound Ports
    Ensure: RDP 
    enabled

Step 21 - Click Review + Create
    Azure validates settings

Step 22 - Create VM
    Click: Create

Wait 5 mins
Deployment starts



Part - Connect Using RDP
    Step 23 - Go To Resource
        After deployment finishes:
        Click: Go to Resource

    Step 24 - Connect to VM
        Connect -> RDP -> Download RDP File

    Step 25 - Open RDP File 
        Connect
            Username Password
            Accept Certificates

        Windows 11 Desktop Opens


Part - Connect to Print Server
    Step 26 - Open File Explorer ( click folder icon )

    Step 27 - Open Network Path
        in address bar type: \\PRINT-SERVER  OR  \\PRINTSERVERIP

        Enter
        Shared printers appear


Part - Connect Shared Printer
    Step 28 - Connect Printer
        Right Click: printer
        Click: Connect

        Windows installs printer driver automatically

        Printer connected


Part - Verify Printer
    Step 29 - Open Printers
        Open Control Panel
        Click: Devices and Printers

        Shared Printer Visible



    



Print Server
    Login to Windows Server VM
        Connect through RDP

    Open Printers
        Control Panel -> Devices and Printers

    Find Printer
        Microsoft Print to PDf

    Open Printer Properties
        RC Printer -> Select: Printer Properties

    Open Sharing Tab
        Click: Sharing

    Enable Sharing
        Tick: Share this printer

    Share Name
        PDF-PRINTER-Shruti

    Apply
        Click: Apply - Ok

    Printer now shared on network





