
We learned TCP/IP printing and how enterprise printers communicate over networks.

    What is RAW printing port number?
    What happens if printer IP is wrong ?

Quick Recap
    We learned TCP/IP printing
    Added network printer
    Create TCP/IP port
    Understood RAW, LPR and IPP protocols

Print Queue Management

Learning Objectives
    What print queue is
    Learn how print jobs are managed
    Understand spooler queue behavior
    Monitor print queue
    Pause and Resume print jobs
    Perform basic queue administration

Topic introduction
    What happens if 20 employees print at the same time ?
    Printer handles jobs one by one

    Print Queue
        This queue stores and manages print jobs

1. What is Print Queue ?
    The system creates a waitingline

    User 1 -> Job1
    User 2 -> Job2
    User 3 -> Job3

            Print Queue

    Whenever user print:
        jobs are temporarily stored
        Processed sequentially

    Queue maintains order.

What is a Print Job ?
    A document waiting to be printed.

    word document
    pdf
    excel report

    Each document becomes: One Print Job

Why Queue Management is important 
    Hundreds of users print daily

    Admins must:
        Monitor stuck jobs
        Pause printing
        Resume printing
        Cancel failed jobs
        Duplicate jobs

    Printing issues occur.

    What happens if one large job blocks queue ?
    All user affected

Queue Operations / Queue States
    Operation

    Deleting    ->  Being removed
    Error       ->  problem occurred
    Offline     ->  printer unavailable
    Pause       ->  temporarily stop printing
    Resume      ->  continue printing
    Cancel      ->  remove job
    Restart     ->  reprocess job

    understanding statuses helps troubleshooting.
    Administrators use these daily.


    Pause vs Resume
        Pause temporarily stops printing. jobs remain in queue
        Resume continues printing from queue


Printer Paper jam occurs
    Admin:
        Pauses queue
        Fixes issue
        Resumes printing

Priority in Print Queues
    Some users or departments may get higher priority

    Finanace department
    HR confidential printing

Spooler and Queue Relationship

    Application -> Spooler -> Queue -> Printer

    Spooler manages queue processing.


What is Print Queue ?
What is print job ?
Why pause queue ? Maintenance/ Troubleshooting
What service manages queue ? Print Spooler


Monitor Queue | Pause / Resume Jobs

What we are going to do:
    Open Print Management
    Open printer Queue
    Create print jobs
    Monitor Queue
    Pause Printer
    Resume Printer
    Pause Individual jobs
    Resume Individual jobs
    Cancel print jobs
    Observe Print Spooler service

Prerequisite:
    You need:
        Windows Server VM running
        RDP connection working
        Print Services role installed
        At least one printer available

    Microsoft Print to PDF
    Office-IP-Printer

Step 1 - Connect to Windows Srver VM
    1. Open browser
    2. Go to: portal.azure.com
    3. Login with azure account

    Open VM
        Click your VM - Print-Server-Kiran
    
    Connect using RDP File
        Enter username and password
        Ok

    
    You are now inside Windows Server

Step 2 - Open Server Manager
    Start 
    search: Server Manager 

Step 3 - Open Print Management
    Inside Server Manager
        Tools (top-right)

    Select: Print Management

    Print Management Console Opens.

Step 4 - Expand Print Server
    On left side:
        Print Server -> Your Server Name

        Printers
        Drivers
        Forms
        Ports

Step 5 - Open Printers Section
    Click: Printers
    You should see installed printers.
    Example:
        Microsoft Print to PDF
        Office-IP-Printer

Step 6 - Open Printer Queue
    Right click printer on Microsoft Print to PDF
    Select: Open Printer Queue

    Queue Window Opens.

Step 7 - Observe Queue Window
    Print jobs
    Job status
    Queue activity

    Intially: Queue will be empty
    No Pending jobs.


Step 8 - Open Notepad
    We create print jobs
    Start -> Notepad

Step 9 - Create first print job
    Type: This is Test Print Job 1

    Print , Ctr + P

    Select Printer
    Choose: Microsoft Print to PDF
    Print

    If using PDF Printer
    Choose: Desktop  Job1.pdf   Save

Step 10 - Create Multiple Print Jobs
    Repeat process 3-4 times
        Test Print Job 2
        Test Print Job 3
        Test Print Job 4

Step 11 - Observe Queue activity    
    Printer Queue Window

    Job 1  - Printing
    Job 2  - Waiting
    Job 3  - Waiting

    Queue maintains order
    Jobs proces sequentially
    Spooler controls workflow

Step 12 - Pause Entire Printer
    Inside Queue Window
    1. Click Printer
        Select Pause Printing

        Printer Paused

Step 13 - Send More Print Jobs
    Now print more documents
        Job 5
        Job 6

    Return to queue

    Job             Status
    Job 5           Paused
    Job 6           Paused

    Note:
        Queue stores jobs
        Printing temporarily stopped

Step 14 - Resume Printer
    Now resume printing

    Click: Printer
    Select: Resume Printing
    Jobs begin processing again

Step 15 - Pause Individual Print Job
    Now pause only one job

    Right click: Specific Print Job
    Job 2 - RC - Pause 
    Changes status to : Paused

    Only selected job paused
    other jobs continue

Step 16 - Resume Individual job
    RC on paused job
    Select: Resume

    Job continues processing

Step 17 - Cancel Print Job
    Now cancel one job
    RC on print job
    Select - Cancel

    Job disappears from queue

    Note: Cancel removes job completely


Step 18 - observe queue becoming empty
    After all jobs finish
        Queue becomes empty again

        completed jobs automatically removed


Step 19 - Open Services Console
    Now we check spooler service

    Win + R 
    Type: services.msc
    Click: OK

    Services window opens

Step 20 - Find Print Spooler
    Find : Print Spooler
    Status: Running
    This service manages:
        Queue
        Print Jobs
        Job processing

Step 21 - Restart Print Spooler
    RC -> Print Spooler
    Click: Restart

    Admins do this when:
        jobs get stuck 
        printing freezes
        queue problems occur


Notes:
    If queues empties too fast
        This is normal

    If jobs get stuck
        printer offline
        spooler issue
        driver issue

    If queue not visible
        RC -> Printer -> Open Printer Queue

        If printing fails.
            Restart Print Spooler Service

    Issue 1 - When Queue Not Opening -> Restart Print Spooler
    Issue 2 - Jobs stuck    
                net stop spooler
              Delete files from:
                C:\Windows\System32\spool\PRINTERS

            Then:
                net start spooler
    
    Issue 3 - Cannot Cancel Job
        Restart spooler service

    Issue 4 - Queue Frozen
        Check:
            Driver
            Printer Connectivity
            Spooler

    Issue 5 - Print Jobs disappears
        Printer completed jobs automatically


Best Practices
    Monitor Queues Regularly
    Remove stuck jobs quickly
    Use naming standards
    Separate departments if needed
    Use reporting tools



Lab Summary
    Today you successfully:
        Opene Print Queue
        Create Print jobs
        Monitored queue
        Paused printer
        Resumed printer
        Paused Individual Jobs
        Resumed jobs
        Cancelled jobs
        Observed Print Spooler Service

    You now understand real enterprise print queue management.
    Today you learned one of the most common real-world administrator tasks — managing enterprise print queues.

        



















