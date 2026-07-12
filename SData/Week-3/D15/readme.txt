Migration Testing

Topic: Migration validation and testing

A company migrated:
    800 printers
    12 office branches
    5000 employees

    from old Windows print servers to Azure cloud printing

    Migration completed successfully

    But next morning,
        Employees cannot print
        Finance printer disappeared
        HR users got access denied
        Print queues got stuck
        CEO's confidential document printed on wrong printer

    was migration actually successful ?

In enterprise projects,
migration is not considered successful until:
    Users can print
    Authentication works
    Permissions work
    Queues work
    Drivers work
    Reports work

    That is what we will learn today.

Part 1 - What is migration validation ?
    Migration validation means verifying that cloud works correctly after migration.


    Suppose company migrates printing system to Azure
    What must be checked?
        can users print ?
        is security working ?
        are printers visible ?

        These are exactly the real enterprise checks

    enterprise validation checklist
        printer visible ?
        Driver working ?
        User Authentication ?
        Queue functioning ?
        Test print successful ?
        Unauthorized users blocked ?

    Why is important ?
        if migration testing is skipped:
            Business downtime
            Printing failures
            Security issues
            User complaints
            Financial impact

        That is why enterprises spend days on validation.

    What if Finance users accidently print on HR Confidential Printer ?
    Security issue

    That becomes: Privacy issue
    Audit issue

    So printer permissions are very important.


Common Real enterprise problems
    problem             real cause
    Printer missing     Import incomplete
    Queue stuck         Spooler crashed
    Access denied       Wrong AD group
    Slow printing       Driver mismatch
    Offline printer     Network issue

Enterprise Migration Flow
    Migration Complete
        Check Pinters
            Check Drivers
                Check Authentication
                    Check Queues
                        Perform Test Printing
                            Production Ready    







Hands-On Practical
    Lab Goal
        Verify migrated printers
        Validate drivers
        Test queues
        Test Authentication
        Troubleshoot failures

    We do not need physical printers
    We will use:
        microsoft print to pdf

    This is used because:
        Safe
        Easy
        No hardware required
        Perfect for Azure labs

    
Part 1 - Login to Azure
    Step 1 - Openn Browser, Open Azure Portal
        https://portal.azure.com
    
    Step 2 - Login
        Azure dashboard opens

            What Azure Portal ?
                Cloud management interface

            This is where enterprise admins manage:
                Virtual machines
                Networks
                Storage
                Cloud printing

Part 2 - Start Cloud Print Server
    Step 3 - Open VM
        Virtual Machines

    Step 4 - Open VM
        CLOUD-PRINT-SERVER

    Step 5 - Verify Status
        Running

    Note: Azure bill money while VM runs

Part 3 - Connect through RDP
    Step 6 - Click Connect
        Click: Connect -> RDP

    Step 7 - Download RDP File
        Download RDP File

    Step 8 - Open File
        Double-click downloaded file

    Step 9 - Login  
        cloudadmin

    Step 10 - Accept Certificate      
        Yes

    Windows Server Desktop Opens


    What is RDP ?
        Remote Desktop Protocol

    Using RDP:
        We remotely control Azure servers
        Exactly like sitting physically in office

Part 4 - Verify Migrated Printer
    Step 11 - Open Settings
        Open Printers
            Bluetooth and Devices -> Printers & Scanners

    Step 12 - Verify Printer
        HR-Printer

        Migration succeeded

    What if printer is not visible ?
        import failed
        driver missing
        migration incomplete

Part 5 - Validate Driver
    Step 13 - Open Printer Properties
        Click Printer
            Printer Properties
            Select: Printer Properties

    Step 14 - Open Advanced Tab
        Click: Advanced

    Step 15 - Verify Driver
        microsoft print to pdf


    Without proper driver:
        printing fails
        queue hangs
        printer crashes

Part 6 - Test Printing
    Step 16 - Open Notepad
    
    Step 17 - Type Message
        Migration validation successful

    Step 18 - Open Print Window
        Click: File -> Print
    
    Step 19 - Select Printer
        Choose: microsoft Print to PDf or ip printer

    Step 20 - Click Print and Save PDF
        migration-test.pdf

    Print successfully

    This proves:
        Printer Working
        Driver working
        Queue working
        Migration succeeded

    
Part 7 - Verify Print Queue
    Step 21 - Open Queue
        dbl click printer

    Step 22 - Observe Queue
        print job appears
        processes
        disappears

    what if job remains stuck ?
        Spooler issue
        Driver issue
        Queue corruption

    Step 23 - Open Powershell - Run as administrator

    Step 24 - Restart Spooler
        Restart-Service Spooler

        Queue service restarted

    This is one of the most common enterprise fixes

    What does spooler do ?
    Handles print jobs

    Print spooler:
        Receives jobs
        Stores jobs
        Sends jobs to printer


Part 8 - Test Authentication
    Step 25 - Open New RDP Session
        Login with user

    Step 26 - Open Shared Printer
        Win + R 
        Type:
            \\CLOUD-PRINT-SERVER

    Step 27 - Verify Access
        Authentication successful

    Security Test

    Step 28 - Login Unauthorized User
        company\

    Step 29 - Attempt access
        Access denied

This is enterprise security validation

Today you performed REAL enterprise cloud migration testing

Exactly same validation happens in:
    Banks
    Hospitals
    IT companies
    Government Organizations

Quick Recap:
    Migration validation
    printer testing`
    Queue monitoring
    driver validation
    Authentication testing
    troubleshooting

    Migration is not successful when printers are imported
    Migration is successful when users can securely print without issues

    