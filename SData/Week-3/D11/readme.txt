Active Directory Basics

Let's quickly recap:
    We learned Direct IP printing
    Understood serverless printing
    Configured printer using IP address
    Installed printer directly on client

    We move into one of the most important enterprise technologies:
    Active Directory

How do companies manage:
    Thoudands of users
    passwords
    printers
    systems

    centrally ?
        Using Active Directory

Today we learn:
    What is AD
    What is LDAP
    Understand domain, users, and Authentication
    Install AD DS role on Windows Server
    How to create Domain Controller
    Promote server to Domain Controller
    How enterprises manage users centrally
    Understand enterprise Identity system

    We use a centralized system called AD to manage users centrally.

What is Active Directory ?
    A Microsoft directory service used to manage users, computers, and resources centrally.

    Think of AD as: A digital employee database for an organization

    AD Stores:
        Users
        Computers
        Groups
        Printers
        Policies

        in centralized database

What Does AD Manage ?
    Active Directory manages:
        Users (employees)
        Computers (machines)
        Groups (departments)
        Permissions (access control)
        Printers

    
    Employees -> Active Directory -> Authentication -> Printers/ Servers/ Apps

What is a Domain ?
    A logical network boundary where AD controls all resources.

    Example:
        company.local
        enterprise.com

What is Domain Controller ?
    Domain Controller is server running Active Directory services            

    It handles:
        Login
        Authentication
        Policies
        User management

    It is the master server
    it controls login and access

What is LDAP ?
    LDAP stands for: Lightweight Directory Access Protocol

    LDAP is a communication protocol used to access Active Directory  

    Example:
        Login system
        User Authentication
        Directory lookup
        User verification
        Searching users in directory

    Why printers integrate with LDAP ?
        User Authentication
        Access Control
        Secure printing

Why AD is important
    Central login system
    Security control
    Group-based access
    Printer access control
    File access control

    Without AD, enterprise management becomes impossible


Why printers integrate with LDAP ?
    User Authentication
    Access control
    Secure printing


Why AD is important for printing 
    User Authentication     -  Secure access
    Group Policies          -  Centralize control
    Printer deployment      -  Easier management
    Permissions             -  Controlled access



AD Components
    Domain  -   Logical boundary
    OU      -   organization structure
    Users   -   employee accounts
    Groups` -   permission management

What is AD DS ?
    AD DS means Active Directory Domain Services
    This is the server role we install.

Why learn This ?
    Because:
        PrinterLogic integrates with AD
        SAFEQ integrates with LDAP
        Equitrac uses AD Authentication
        enterprise printing depneds heavily on identity management.


Lab Objectives
    Installing AD DS role
    Create Domain Controller
    Configure domain
    Verify AD installation

Requirements
    Azure account
    Windows Server VM
    RDP Access

    We will use the Windows server 2022 VM as Domain Controller

Part 1 - Connect to Windows Server VM
    Step 1 - Open Azure Portal
        Open browsers: https://portal.azure.com

    Step 2 - Open Virtual Machines
        Search: Virtual Machines

    Step 3 - Open Server VM
        LAB-PRINT-SERVER 

    Step 4 - Start VM
        if stopped: Click Start

    Step 5 - Connect Using RDP
        Click: Connect -> RDP

        Download RDP file

    Step 6 - Login
        Username:
            printadmin
        Password: Your Password

        Windows Server desktop Opens


Part 2 - Install Active Directory Domain Services
    Step 7 - Open Server Manager
        Usually opens automatically

        If not: Windows Key
        Type: Server Manager
        Open it

    Step 8 - Open Add Roles Wizard
        Click Manage -> Add Roles and Features
        Next

    Step 9 - Installation Type
        Select: Role-based or feature-based installation
        Click: Next

    Step 10 - Server Selection
        Select current server
        Example: LAB-PRINT-SERVER
        Click: Next

Part 3 - Select AD DS Role    
    Step 11 - Select Server Role
        Active Directory Domain Services

        Popup appears:
            Click: Add Features
            Click: Next
    
    Step 12 - Features
        Leave Default
        Click: Next

    Step 13 - AD DS Information
        Read summary
        Click: Next

    Step 14 - Install Role
        Click: Install

        AD DS installed

Part 4 - Promote Server to Domain Controller
    Step 15 - Post Deployment Notification  
        After installation:
            click notifcation flag at top
            Click:
                Promote this server to a domain controller

Part 5 - Create New Domain  
    Step 16 - Deployment Configuration
        Select: Add a new forest

    Step 17 - Root Domain Name
        Type:   company.local
        click: Next

Part 6 - Domain Controller Options
    Step 18 - Forest Functional Level
        Leave Default

    Step 19 - Domain Functional Level
        Leave Default

    Step 20 - Set DSRM Password
        Create password:
            Admin@1234
        
        Click: Next
    
    Step 21 - DNS Options
        Ignore warning
        Click: Next


    Step 22 - NetBIOS Name
        Auto filled:
            COMPANY
        Click: Next

    Step 23 - Paths
        Leave Default
        Click: Next

    Step 24 - Review
        Review Settings
        Click: Next

    Step 25 - Prerequisite check`
        Wait for validation
        Warnings are normal

    Step 26 - Install
        Click:  Install

    Server restarts automatically.


Part 7 - Login to Domain
    After promotion: 
        Server becomes: Domain Controller
    
    Now login changes to: DOMAIN\User

    What Domain did we create?
        company.local

    What is NetBIOS Name? 
        company.local`

        windows shortened this to 

        COMPANY


    After restart
    Go to portal -> Open Server
    Verify VM Running

    Reconnect THrough RDP
        Connect -> RDP

        Download RDP, Open RDP

        Click Connect

    Earler you used: printadmin
    Now use:
        COMPANY\Administrator

        Administrator ? domain admin account

        password ? DSRM Password

        Ok
        Click Yes ( security popup )
    
    Then Windows server opens

    Now your server is officially:
        Domain Controller
        Active Directory Server



        
    Step 27 - Reconnect using RDP
        Connect again

    Step 28 - Login using Domain Account
        Username: COMPANY\Administrator
        Password: Your admin password

    Domain Controller ready

Your domain controller promotion succeeded.

You originally created/logged into the VM using:

azureadmin

After promoting the server to Domain Controller, that account became a domain account:

COMPANY\azureadmin

So now you are logging into the domain successfully.

What Happened Internally

Before promotion:

azureadmin was a local server administrator

After promotion:

The server became a Domain Controller
Local accounts are converted into domain-managed accounts
azureadmin became part of the domain

That is why this works:

COMPANY\azureadmin