Microsoft Universal Print
    Let's quickly recap:
        Learned cloud printing basics
        Compared Hybrid vs Cloud Printing
        Simulated remote users to printers
        Understood modern enterprise printing trends

    Today we move into Microsoft's cloud printing platform: Microsoft Universal Print

Learning Objectives:
    Understand Universal Print architecture
    Learn Microsoft cloud printing workflow
    Understand Universal Print Connector
    Install Universal Print Connector
    Register printers to cloud platform
    Understand cloud-managed printing

    This is a modern Microsoft enterprise printing solution

Topic Introduction:
    Traditional printing requires:
        Print servers
        VPNs
        Local infrastructure

    But what if users work remotely ?
    Microsoft introduced: Universal Print

    A cloud-based printing platform integrated with Microsoft 364 and Azure

What is Universal Print ?
    Microsoft cloud-based print management service.

    Instead of managing printers locally:
        Printers are managed through cloud

    Suppose your company has:
        Mumbai Office
        Pune Office
        Bangalore Office
        Delhi Office

    And 5000 employees

    Would you like to maint 50 Print Servers
    Hundreds of Printer Drivers
    Printer Migrations
    VPN Connections

    or would you prefere:
        Cloud managed printing
        Centralized administration
        Easy printer deployment

        Which option sounds better?

        That is why Microsoft Created: Microsoft Universal Print
        It is Microsofts cloud-based printing solution

Universal Print is a cloud print service hosted in Microsoft Azure
    user -> Print Server -> Printer

    We use:
        User -> Microsoft 365 -> Universal Print -> Printer

    No traditional print server required


    Where does print management happen ?
    In the cloud

Example
    Employee in Pune
        Microsoft Universal Print
            Printer in Mumbai Office

    Microsoft designed Universal Print  to support:
        Remote work
        Cloud-first companies
        Hybrid environments
        Reduced print server dependency

    Traditional             Universal Print
    Local print servers     Cloud-managed
    VPN often required      Internet/ cloud access
    Complex infrastructure  Simplified management
    On-premises dependency  Microsoft cloud integration


    Components
        Universal Print Service -> Cloud management
        Connector   -> Connects legacy printers
        Azure AD    -> Authentication
        Printer     -> Physical device

        
What is Universal Print Connector ?
    The Universal print connector is:
        A small application installed on windows server
    its job:
        Connect local printers to Microsoft cloud

        Connector acts as bridge between cloud and printer

What Printers can be used 
    Two printer types:
        Universal print ready   -   Native cloud-supported
        legacy printers         - require connector


Why Organizations use Universal Print
Traditional Printing        Universal Print
Print Server required       No
VPN Often required          No
Driver management           Simplified
Cloud ready                 Yes
Microsoft 365 integration   Yes


Universal Print Architecture
    User Device -> Azure AD -> Universal Print -> Universal Print Connector -> Printer
      print job   Authentication     receives job    printer prints

What is Universal Print Connector ?
    Most Organizations already have printers
    Universal Print Connector acts like a bridge

    Cloud -> Universal Print Connector -> Existing Printer


Requirements for Universal Print
    Microsoft 365 License
        Microsoft 365 E3
        Microsoft 365 E5
        Business Premium

    Azure AD User
        Required

    Windows Server 
        Connector Installation

    Printer
        Physical or Virtual

Universal Print Benefits
    No Print Server
    Cloud Managed
    Remote Printing
    Secure Authentication
    Azure AD Integration
    Centralized administration

Real enterprise products usign similar concepts:
    PrinterLogic SaaS
    YSoft SAFEQ Cloud
    Equitrac Cloud
    Ricoh Streamline NX
    Microsoft Universal Print


Enterprise example:
    A company with remote employee uses:
        Azure AD
        Microsoft 365
        Universal Print

    Employees print securely from home without VPN




Microsoft Universal Print 
Hands-On Practical

Install Universal Print Connector and Register Printer

LAB Objective
    Create Microsoft 365 Test environment
    Verify Universal Print Licensing
    Create Cloud Print Server
    Install Universal Print Connector
    Register Printer to Universal Print
    Share Printer
    Connect Windows 11 Client
    Submit Cloud Print Job

Note: Universal Print is NOT free
    You need:
        Microsoft 365 Developer Tenant \
        Microsoft 365 Business Premium Trial \
        Enterprise Microsoft 365 Tenant    

    before doing anything verify:
        Can you login here?
            https://admin.microsoft.com

        If YES -> Continue
        If NO -> Create Microsoft 365 Trial first

Part 1 - Verify Microsoft 365 Tenant
    visit: https://admin.microsoft.com
    Login: admin@yourcompany.onmicrosoft.com
            Opens Microsoft 365 Admin Center


    What is the difference between Azure Portal and Microsoft 365 Admin Center ?
        Azure Portal: VMs, Networking, Storage
        Microsoft 365 Admin Center: Users, Licenses, Universal Print, Exchange, Teams

Part 2 - Verify Universal Print License
    In Microsoft 365 Admn center
        Billing
            Licenses

    Look for:
        Microsoft 365 Business Premium
        Microsoft 365 E3
        Microsoft 365 E5


    What if i don't see Universal Print ?
        You need:
            Trial License
            Business Premium
            E3
            E5

Part 3 - Login Azure
    Open Azure Portal
    Search: VM
    VM: Running

Part 4 - Connect to Server
    Open VM
    Click: Connect -> RDP
    Windows Server Opens

Part 5 - Verify Internet
    Open Edge Browser
    Visit: https://www.microsoft.com
    note: Internet working

Part 6 - Install Print Services Role
    Open Server Manager
    Manage->Add Roles and Features
    Role Based Installation
    Select: Local Server
    Next
    Tick: Print and Document Services
    Add Features Next
    Install
    Print Services Installed

Part 7 - Verify Printer Exists
    Open:
        Settings
            Bluetooth and Devices
            Printers and Scanners
        
        Look for:   
            Microsoft Print to PDF

        If not found:
            Control Panel
                Programs
                Turn windows features on or off
                enable: microsoft print to pdf
                click: Ok
        Virtual Printer installed

    
PART 8 – DOWNLOAD UNIVERSAL PRINT CONNECTOR
    Step 23
        Inside VM Browser

    Open:
        https://aka.ms/UPConnector

    Microsoft downloads:
        UniversalPrintConnectorInstaller.exe
    
    QUESTION
        "What does Connector do?"

    Answer:
        It connects local printers to Microsoft Cloud.

PART 9 – INSTALL CONNECTOR
    Step 24
        Open Downloads folder.

    Step 25
        Double Click: UniversalPrintConnectorInstaller.exe

    Step 26
        Click:Next

    Step 27
        Accept License.

    Step 28
        Click:Install

        Wait.

        Installation Complete

    Step 29
        Click:  Launch Connector

PART 10 – CONNECT TO MICROSOFT CLOUD
    Step 30
        Connector opens.
        Click: Sign In

    Step 31
        Login using: admin@yourcompany.onmicrosoft.com

        Enter password.
        Complete MFA if asked.
        Wait.

        Connector Connected

        QUESTION
        "What just happened?"

        Answer:
        Connector registered with Microsoft Universal Print Service.

PART 11 – REGISTER PRINTER
    Step 32
        Connector shows printer list.

    Example:
        Microsoft Print To PDF
        Tick checkbox.

    Step 33

        Click: Register

        Wait.

        Printer Registered

PART 12 – VERIFY IN UNIVERSAL PRINT
    Step 34
        Open Browser.
        Navigate: https://admin.microsoft.com

    Step 35
        Open:  Show All

    Step 36
        Open:  Universal Print

    Step 37
        Click:   Printers

        You should see:
            Microsoft Print To PDF
            Printer Visible In Cloud

PART 13 – SHARE PRINTER
    Step 38
        Open Printer.

    Step 39
        Click: Share Printer

    Step 40
        Choose:  All Users  or PrintUsers Group
        Save.

        Printer Shared


Part 14 - Create Windows 11 Client

Part 15 - Login Same microsoft account
    Settings -> Accounts -> Access work or school
    Connect
    Login: 

Part 16 - Install Cloud Printer
    Open:
        Settings -> Printers and Scanners
        Add Printer
        Universal Print Discovers: Microsoft Print To PDf
        Click: Add Device
        Cloud Printer Installed

Part 17 - Test Print
    Open Notepad
        Hello
        File -> Print

        Select Print to PDf
        (Cloud Registered Version)    

        save as Universalprinttest.pdf



Part 18 - Verify Print Job
    Return to: Microsoft 365 Admin Center
    Open: Universal Print -> Printer -> jobs
         Completed

        Job visible in












