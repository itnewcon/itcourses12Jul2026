Print Server Installation

Lets quickly recap what we completed so far:
    Session 1 - Enterprise printing overview + Azure Basics
    Session 2 - Create Azure Virtual Machine
    Session 3 - Windows Server Basics + Firewall + Updates

real print server configuration.
Today, your windows server will start behaving like an Enterprise print server.

    Why do we install updates ?
    What is firewall used for ?

Learning Objectives
    Understand print architecture
    Learn how printing works internally
    Understand spooler service and printer drivers
    Install Print Services role
    Open and explore Print Management Console

INtroduction
    when you click PRINT, what actually happens ?
        Computer -> Printer -> Done

        User -> Application -> Print Driver -> Spooler -> Printer
        What do you think spooler does ?
        it holds the print job in queue

    But internally, many things happen:
        Data processing
        Queue Creation
        Driver communication
        Print job management

    This complete process is called PRINT architecture.


Basic Print Flow
    Step 1 - User sends print request
        windows receives the request

    Step 2 - Printer Driver Converts Data
        Every printer Understands its own language
        Driver acts like a translator

        HP printer needs HP format
        Canon printer needs Canon format

        The driver converts document into printer-readable format

    Step 3 - Print Spooler Processes Job
        Now the print spooler takes over
        Spooler temporarily stores print jobs

        Why ?
            Printer may be busy
            Multiple users may print together
        
        The spooler creates a queue

    
    Step 4 - Printer Receives Job
        Finally,
            job reaches printer
            Printer starts printing


    What is Print Server ?
        A centralized server that manages printers and print jobs.

        Print Server is a Central System that:
            Manages printers
            Manages users
            Controls printing
            Tracks usage

        Why not connect printer directly to user ?
            No control
            No tracking
            No security

        Instead of connecting users directly to printers:
            Users connect to print server
            Print server manages everything

        Benefits:   
            centralized management
            driver management
            Better Security
            Queue Management
            easier troubleshooting

        Thats why Enterprise use print servers.

    What is Print Spooler ?
        Print Spooler is a Windows Service
            Stores print jobs
            Stores them temporarily
            Sends them one by one

            What happens if spooler stops?
                Printing will stop
                Restart spooler service


    What are Printer Drivers ?
        printer understands only machine language.

        driver converts documents -> Printer language

        word file -> converted -> printable format

        Types of Drivers
            Manufacturer drivers
                HP
                Canon
                Epson
            
            Generic drivers
                Basic functionality

        Correct driver is very important in Enterprise.


    Print Management Console
        Windows provides a tool called:
            Print Management
                It helps administrators:
                    Add printers
                    Manage Queues
                    Install Drivers
                    Monitor Printers



Hands-On

Step 1 - Connect to Windows Server VM
    Open Azure Portal
    Connect to your VM using : RDP (Remote Desktop)
    You should now see Windows server Desktop

Step 2 - Open Server Manager
    Once logged in:
        Open Server Manager
            Start
            Search Server Manager

Step 3 - Install Print Services Role
    Now we install the main printing role

    1. In Server manager -> Manage (top right)
    2. Click: Add Roles and Features

    Wizard Starts ( install roles step by step )
        Click:   Next Next

    Installation Type
        select:
            Role-based or feature-based installation
            Next
        
Step 4- Select Server
    Select your current server - PRINT-SERVER-YOURNAME
    Next        

    Why do we select server ?
    To install role on correct machine.

Step 5 - Select Print Services Role
    Find: Print and Document Services

    Check the box 

    Popu appears:
        Add Features

    Click Add Features

Step 6 - Features
    Keep default
    Next

Step 7 - Print Services Options
    You will now see:
        PRINT and DOCUMENT SERVICES
        Click Next

    Role Services:
        Select Print Server

        Optional:
            LPD Service
            Internet Printing

        What is Print Server role doing ?
            Enabling server to manage printers

        Next

Step 8 - Install Role
    Click: Install
        Wait for installation to complete.

    After completion 
        Close

Step 9 - Verify Installation
    After completion:
        Server officially becomes Print Server


Step 10 - Open Print Management
    Now we open management console

    Server Manager -> Tools -> Print Management

    OR
    Start
    Search: Print Management

    New Window Opens

    This is the main tool to manage printers

Step 11 = Explore Print Management
    Print Servers -> Your Server Name

    You will see:
        Printers
            list of printers

        Drivers
            installed drivers

        Ports    
            connection methods

            To connect printer via IP or USB


Step 12 - Verify Installation 
    Print Server role installed ?
    Print Management opened ?
    Server visible ?


Step 13 – Verify Print Spooler Service
    Now check spooler.

    Steps:
        Press:
            Win + R
        Type:
            services.msc
        Find:
            Print Spooler

        Verify:
            Running

Step 14 - What We Achieved Today
    Understood print architecture
    Learned print flow
    Understood print spooler
    Learned printer drivers
    Installed Print Services role
    Opened Print Management console
    Verified spooler service

    Your server is now officially a Print Server.

Quick Recap:
    Print architecture = full print workflow
    Driver = translator
    Spooler = queue manager
    Print Server = centralized printer control
    Print Management = administration console
