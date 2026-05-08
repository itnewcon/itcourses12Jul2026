
Let's quickly recap:
    Session 1 - Enterprise printing concepts + Azure Setup
    Session 2 - Created Virtual Machine + Connected using RDP

    Today we will start working inside the server - just like real system
    administrators

    What is VM ?
    What is RDP used for ?

    Today we will prepare this server for Enterprise Use.


Learning Objectives
    By the end of today, you will:
        Understand what Windows Server is
        learn roles and features concept
        Understand basic server management
        Configure windows server settings
        Install updates
        Configure Windows Firewall
        
        Today is important because this VM will become our Print Server later.

What is Windows Server ?
    Windows Server is a special version of Windows designed to manage networks, users 
    and services.

    What's the difference between Win 11 and Win Server ?
        Windows 11 -> Personal use
        Windows Server -> Enterprise Management

    Windows Server is designed for ?
        managing systems
        running services
        handling multiple users
        Enterprise environments

        powerful version of Windows for organizations

        It is used to:
            Manage users
            Host applications
            Control network resources
            Run services like printing, AD, DNS

    In our course, this server will act as:
        Print Server
        Domain Controller
        Management system

Roles and Features
    In Windows Server, we don't install software randomly
    We install Roles and Features

    What is a Role ?
        A role is: a major function of the server

        Examples of Roles:
            Print Server
            Active Directory Domain Services
            Web Server (IIS)

        Role = What Job the server does
        if this server is for printing, what role doe we install ?
        print server

    What is a Feature ?
        Feature supports the role
        A feature is :
            Supporting functionality

        Examples:
            .NET framework
            Backup tools
            Management tools

        Feature = Extra tools to support roles

        Role = Job (Teacher)
        Feature = Tools (Books, Whiteboard)

    Server Management Basics
        Windows server is manged using tools.
        Now let's Understand how we manage a server

        Main Tool: Server Manager
            This is the control center
            This is the main dashboard
                It helps you:
                    Add roles and features
                    Monitor system
                    Check status

            Other Tools
                Task Manager
                Services (services.msc)
                Event Viewer

            Sections:
                Dashboard
                Local Server
                Tools

            This is your control panel for server

            Why do we need monitoring ?
                Detect issues
                improve performance

Windows Firewall (Basic Understanding)
    Now Security
    Firewall is like a security guard

    It allows or blocks traffic
    Protects server from unauthorized access

    Example:
        RDP uses port 3389
        Firewall allows this port -> you can connect
        If blocked -> Connection fails

        We must configure Firewall carefully
    
Windows Updates
    Why updates are important ?
        Security Patches
        Bug fixes
        performance improvement

    Without updates:
        System becomes vulnerable


Hands-On
    Goal: 
        Configure Windows Server
        Rename Server
        Check network
        Install updates
        Configure firewall

Before start    
    Make sure:
        You are connected to your VM using RDP
        You can see Windows Desktop (Server)

    Step 1 - Understand your screen
        When you login, you will see:
            Desktop (blue screen)
            Taskbar (bottom)
            Start button

            This is real windows machien, just running in clound.

    Step 2 - Open Server Manager
        Click Start button (bottom left)
        Type: Server Manager
        Click Server Manager

        What you see:
            Dashboard
            Local Server
            Manage menu

        This is the main control panel of windows server

    Step 3 - Rename the Server
        why ?
            So we can identify server easily in Enterprise

        In server manager
        click Local Server (left side)

        Look at:
            Computer Name ( example: WIN-***** )

        Click on Computer Name
            New window opens

        Click Change
            Type: PRINT-SERVER-YourName

        Click Ok

        Restart Required ? Ok 
        Close

        Click Restart Now

        2 mins wait 
        After restart
        Reconnect using RDP


    Step 4 - Check Network (IP Address)
        Why important ?
        Printer communication always happens using IP address

        Click Start
        Type: cmd (Open Command Prompt)

        Type: ipconfig (press enter key)
            IPv4 Address -> 10.*.*.*

        This is your server's network identity

    Step 5 - Install Windows Updates
        Why ?
            Updates fix bugs and improve security

        Click Start
        Settings (GEar icon)

        Click Windows Update
        Click : Check for updates
            Wait for scan

        Click: Download and Install

        If restart required:    Click restart

        In real companies, this step is mandatory.


    Step 6 - Open Firewall Settings
        Why ?
            Firewall controls which traffic is allowed or blocked

        Start
        Type: Windows Defender Firewall
        Click it
        Click: Advanced Settings (left side)

        New window opens:
            Windows Defender Firewall with Advanced Security
        
    Step 7 - Understand Firewall Rules
        You will see:
            Inbound Rules
                Which firewall rule is critical for RDP?
                    Remote Desktop - User Mode (TCP-In) must be enabled to allow RDP over port 3389

            Outbound Rules

        Click:
            Inbound Rules
        
        These are rules for incoming connections


    Step 8 - Check RDP Rule
        Why ?
            IF RDP is blocked, you can not connect to server.

            In inbound rules : Remote Desktop TCP-In - User Mode
            Enabled - Yes
            Allow


            If not enabled ? RC -> Click Enable Rule


    Step 9 - What happens if firewall blocks printer port ?
        Printing will fail

        Later we will open:
            Port 9100 (printing)
            Other required ports

    Step 10 - Final Check
        Server Renamed
        VM restarted
        IP Checked
        Updates Installed
        Firewall Opened
        RDP working


When not using VM ...
    Azure Portal
    Click VM
    Click Stop

    Otherwise billing will continue


What we Achieved Today
    Understood Windows Server
    Learned Roles and Features
    Explored Server Manager
    Configured basic settings
    INstalled updates
    Configured firewall
    VErfied RDP access

    Your server is now ready for real work.

Summary:
    Windows Server = Enterprise OS
    ROles = main job
    Features = supporting tools
    Server manager = control panel
    Firewall = security layer
    updates = system protection
    
                
        