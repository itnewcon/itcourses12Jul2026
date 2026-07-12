TCP/IP Printing
    We worked with Virtual Printing using Microsoft Print to PDF

Learning Objectives
    Understand TCP/IP printing
    Learn RAW, LPR and IPP protocols
    Understand how network printers work
    Createa TCP/IP printer port
    Add an IP printer to Windows Server

    This is one of the most common enterprise printing methods.

Part 1 - INtroduction
    What is Virtual Prining ?
    Does Virtual Prining use spooler service ?

    Today we move to real enterprise networking concepts - TCP/IP printing
Part 2 - TCP/IP printing
    What is TCP/IP printing ?
        In enterprise, printers are connected to the network using IP addresses.

        192.168.1.250

        Instead of USB cable, computers communicate using network.

        User PC -> Network -> IP Printer

    What is advatage of network printer ?
        shared access
        central management
        remote printing

    What is TCP/IP Port ?
        A TCP/IP port is the communication channel used to talk to printer.

        IP address - printer location
        Port - communication door
            Port 22 - SSH - you can connect to remote machine - gitbash
            Port 80 - http - you can host websites on the machine - 
            Port 443 - https - encrypted communication channel

    Can system communicate without correct IP ? No


    Raw Printing Protocol
        RAW (Port 9100)
            RAW is the most commonly used enterprise printing protocol.
                Fast
                Simple
                Default in many printers

        Why enterprises prefer RAW ?
            Faster communication

    LPR/LPD printing
        LPR = Line Priner Remote

        Older UNIX/Linux style printing protocol
            Queue-based
            More traditional

        Port : 515


        is LPR newer than RAW ?  No

    IPP Printing
        IPP - Internet Printing Protocol
            Modern internet-based printing protocol

        Secure
        Internet-enabled
        Remote printing

        Port: 631

        Which protocol is useful for cloud printing ? IPP 

    Protocol    Port        Usage
    RAW         9100        Fast enterprise printing
    LPR         515         Legacy UNIX printing
    IPP         631         Secure cloud printing

Part 3 - Hands-On
    Lab Goal:
        Create TCP/IP printer port
        Add network printer
        Understand IP-based printing

    We will have logical printer with fake IP or Dummy IP
    Same process you may follow for Existing printer IP


    Step 1 - Login to Windows Server VM
        Open Azure Portal
        Start VM if stopped
        Connect using RDP

        Assuming its a print server

    Step 2 - Open Print Management
        Start
        Print Management
        Open Tool (top right)

        Exapnd:
            Print Servers
                PRINT_SERVER_YourName
            
    Step 3 - Open Printers Section
        Click: Printers
        Right Click on the named printer 
        Select: Add Printer       

    Step 4 - Add Printer Wizard
        Wizard Opens
        Select: Add a TCP/IP or Web services Printer by IP address or hostname

        Click: Next

    Step 5 - Enter Printer IP Address
        Not imoportant Step
            Type of Device: TCP/IP device
            Type the IP address
                192.168.1.250

            Port Name auto-generates

            uncheck auto detect printer driver to use
            Next

            
        What happens if IP address is wrong ?
            Printer unreachable
            connection failure

        Additional Port Information Required
            Windows tries detecting printer
                Since no physical printer:
                Detection may fail

            Device Type
                Standard    - Generic Network Card
            Next

    Step 6 - Driver Installation   
        Select : Install a new Driver  
        
    Step 7 - Printer Installation
        Select Generic / Text Only

        Click Next
  
    Step 8 - Name the Printer
        Office-IP-Printer

        Click Next

    Step 9 - Sharing Options
        Select: Do not share this printer
        Next

    Step 10 - Print Test Page
        Optional:   Print test page

        This is expected in virtual lab without real hardware

        Finish
    
    Printer added Successfully.

    Step 11 - Verify TCP/IP Port`
        Click: Ports
        Your newly Created TCP/IP port
        This port connects server to printer over network.

    

    Step 12 - View Printer Properties
        Right Click on printer: Properties
        Tabs:
            Gneral
            Ports
            Advanced
            Sharing

        These settings are heavily used in enterprise


What happened internally
    When we added printer:
        Windows create TCP/IP port
        stored printer IP address
        installed driver
        configured communication protocol
        connected printing service to network printer

    In Offices:
        printer are connected to LAN
        Users print using printer IP
        Centralized print servers manage printers

    Banks, Schools, Hospitals, IT Companies



Debugging Techniques
    Issue 1: Print Server Role service is not properly installed
        Open PowerShell as Admin

        Step 1 : Verify Print Server Installed
           > Get-WindowsFeature Print-Server

            If it returns nothing, install it using:
                    > Install-WindowsFeature Print-Server -IncludeManagementTools

                        Then restart:
                    > Restart-Computer

            If it returns Print-Server but causing same problem again
                    > Remove-WindowsFeature Print-Server
                    Then Install again:
                    > Install-WindowsFeature Print-Server -IncludeManagementTools

                This almost always restores.

    If Still Missing:
        Sometimes the Print Spooler Service is stopped
        Win + R

        Type: services.msc
        Find:   Print Spooler

        Make Sure:
            Status = Running
            Startup Type = Automatic
        
        If stopped:
            Click Start

        Then reopen Add Printer Wizard



Troubleshooting Section 
    Issue 1 - Printer Cannot Be Reached
        Wrong IP, Firewall Blocked, Printer offline

        Fix: Ping printer IP

    Issue 2 - Driver Not Found
        Use: Generic/ Text Only

    Issue 3 - Port Creation Failed
        Invalid IP
        Network Restriction

        Fix: Re-enter correct IP, Check connectivity

    Issue 4 - Print Job Stuck
        Restart Spooler

    Issue 5 - Access Denied
        Run as Administrator


Questions ?
    What is TCP/IP printing ?
        printing using network ip address

    What is default RAW Port ? 9100

    Which protocol is more cloud friendly ? IPP

    Why enterprise use network printers ? Centralized Access


Summary:
    TCP/IP Printing
    RAW, LPR, IPP protocols
    Port numbers
    Created TCP/IP Port
    Added IP printer

Today we moved from virtual printing int real enterprise network printing concepts.    