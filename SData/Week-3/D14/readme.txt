Import Microsoft Printers to Cloud

We learned Active Directory
Created users and groups
Configured printer Authentication
Assigned printers through AD groups
Controlled access using permissions


Learning Objectives
    Understand printer migrations basics
    Learn why enterprises migrate printers
    Export printer configurations
    Import printers into another server
    Simulate cloud migration using Azure VMs
    Understand print server translation workflow

    This is a real enterprise administrations task

Topic introduction
    What happens when companies move infrastructure to cloud ?

    Do administrators manually recreate:
        200 printers
        drivers ?
        Queues
        Ports

        That would take huge effort

    Instead Organizations: Export and Import printers


1. What is Printer Migrations
    printer migrations means transferring:
        Printer configurations
        drivers 
        Queues
        Ports
        permissions

        from one server to another.


2. Why Companies Migrate Printers
    Reason

    Cloud adoption      -   Modern infrastructure
    Centralized Management -  Easier administration
    Remote printing     -   work from anywhere
    Cost optimization   - reduce hardware

3. Migration Types  
    server-to-server    -   Old print server -> New print server  
        Old server: On-Premises Print Server
        New Server: Azure Cloud Print Server
      
    on-prem to Azure    -   local -> cloud
    hybrid      -  Local + Cloud


Why Organizations migrate printers ?
    Centralized Management
    Move to cloud
    server replacement
    infrastructure upgrade
    disaster recovery
    data center migration


What gets migrated
    during migrations:
        Printers, Printer Queues, Drivers, Ports, Shared printer settings

        can all be transferred

Export vs Import
    Export                              Imporrt
    Backup printer configurations   -   Restore configuration
    Source server                   -   Destination server
    Creates migration file          -   Reads migration file

Microsoft Printer Migration Tools
    Print Management     -  Export/ Import printers
    Universal Print     -   Cloud printing
    Printer Migration Wizard - Backup/restore printers

What usually does not migrate automatically
    Hardware devices
    Physical cables
    Some vendor-specific drivers

Example:
    Old windows print server
        Export Printers
            Azure Windows Server
                Import Printers

    Azure Printing Architecture
        Users
            Azure VM Print Server
                Universal print/ shared printer
                    Virtual or Physical printer


What tool is used ?
    Windows provides:
        Print Management Console
            inside it: Printer Migration Wizard

What is a Printer Export File ?
    When exporting printers:
        Windows creates:
            .printerExport file

        This file contains:
            Printers
            Drivers
            Ports
            Queues

What is Azure Print Server ?
    In our lab:
        Azure VM acts as:
            Cloud Print Server

        enterprise cloud migration
        hybrid infrastructure

Important Migration Considerations
    Before migrations:
        Verify drivers        
        Check compatibility
        Backup print server
        Test connectivity
        Validate imported printers


Real enterprise scenario:
    A company moves from:
        Local data center
            To
        Azure Cloud

    Admins export all printers    
    then import them into azure print server


Hands-On Practical

Practical Objectives
    create azure cloud print server
    export printers from existing windows server
    transfer printer backup file
    import printers into azure print server
    test cloud printing

What you need ?
    Azure Account
    Windows Server VM
    RDP Access
    Internet Connection
    Microsoft Print to PDF

Since we do NOT have Physical printers
    We will use:
        Microsoft Print to PDF
        as our enterprise printer

    Safe
    Free
    Perfect for labs
    Works fully in Azure


Lab Architecture
    Source Print Server
    (Old Print Server)
         Export

    Printer Backup File
            Import

    Cloud Print Server
    (Azure VM)


Part 1 - Login to Azure
    Step 1 - Open Browser and Open Azure Portal
        https://portal.azure.com

    Step 2 - Login
        Email
        password
    
    Azure dashboard opens

Part 2 - Start existing print server VM

    Step 3 - Search VM
        At top search bar:
            Type: Virtual Machines
            Click it
        
    Step 4 - Open Existing VM
        LAB-PRINT-SERVER

    Step 5 - Check VM Status
        Running

        if stopped:
            click : Start

    
Part 3 - Connect to Source Server
    Step 6 - Open RDP Connection
        Connect -> RDP

        Download RDP File
        Click: Download RDP File

        Open RDP File
        Double click file

    Click Connect
        Login: administrator
        enter password

    Source Print Server Opens.

Part 4 - Verify Printer Exists
    Step 7 - Open Settings

    Step 8 - Open Printers
        Bluetooth and devices -> Printers and Scanners

    Step 9 - Verify Printer
        Microsoft Print to PDF    
            Or
        HR-Printer

        Printer available

Part 5 - Open Print Management
    Step 10 - Open Server Manager
        Server Manager

    Step 11 - Open Print Management
        Tools -> Print Management

    Print Management Console Opens

Part 6 - Export Printers
    Step 12 - Expand Print Servers
        Print Servers

    Step 13 - Select Local Print Server
        PrintServerMS

    Step 14 - RC Server
        Click: Export printers to a File

        Printer migration wizard opens

    Step 15 - Click Next
    Step 16 - Select Export Location
        Click: Browse

    Step 17 -Create backup folder
        New Folder : PrinterBackup

    Step 18 - Save Export File
          printersExport.printerExport

        Full Path: C:\PrinterBackup\printersExport.printerExport

        Save

    Step 19 - Click Next

    Step 20 - Waif for Export
        30 Seconds or 2 mins.

    Step 21 - Click Finish

Part 7 - Create Cloud Print Server
    Step 22 - Return to Azure Portal

    Step 23 - Create New VM
        Search: Virtual Machines
        Click: Create -> Azure Virtual Machine
        Click: Review + Create

    Step 24 - Click Create
        Wait 5 - 10 minutes

    Cloud print server VM Created

Part 8 - Connect to Cloud print server
    Step 25 - Open New VM
        Click: Cloud-Print-Server

    Step 26 - Connect using RDP
        Click: Connect -> RDP

        Download file

    Step 27 - Open RDP file
        Double click it

    Step 28 - Login
        username: cloudadmin
        password: ***

        Cloud server desktop opens

Part 9 - transfer export file
    Step 29 - minimize cloud VM
        go back to source VM

    Step 30 - Open Backup Folder
        Go to: PrinterBackup

    Step 31 - Copy Export File
        copy: printerExports.printerExport

    Step 32 - Paste into Cloud VM
        Paste on: Desktop of cloud VM

        If copy-paste not working
            Enable clipboard in RDP:
                Disconnect RDP
                Edit RDP settings
                Enable clipboard

            Or use:
                OneDrive
                Azure File Share
            
        Export file transferred

Part 10 - Import Printers into Cloud Server
    Step 33 - Open Server Manager
        Inside cloud VM
    
    Step 34 - Open Print Management
        Tools -> Print Management

    Step 35 - Expand Print Servers
        Select local server

    Step 36 - RC Server
        Click: Import printers from a file
        Import printers from a file
        Import wizard opens
    
    Step 37 - Browse File
        Select: printersExport.printerExport
        Click: Next

    Step 38 - Wait for import

    Printer import completed

    Step 39 - Finish

Part 11 - Verif Imported Printers
    Step 40 - Open Printers
        Goto: Bluetooth and Devices -> Printers and Scanners
    
    Step 41 - Verify Printer Exists
        HR-Printer

    Printer imported successfully.

Part 12 - Test Cloud Printing
    Step 43 - Open Notepad
        Type: ??

    Step 44 - Print Document    
        Click: File -> Print

    Step 44 - Select Printer
        Microsoft Print to PDF

    Step 45 - Click Print

    Step 46 - Save PDF
        File Name:  cloud-test.pdf

        Save on Desktop

    Cloud printing successful

What you Learned
    Azure cloud print server creation
    Printer export process
    Printer migration
    Printer import
    Cloud-based printing workflow


Real enterprise use case
    This same process is used in:
        Microsoft Universal Print
        PrinterLogic Migrations
        SAFEQ deployments
        Equitrac cloud migration
        Hybrid enterprise printing

Today you completed a real enterprise cloud migration lab    


