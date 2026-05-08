Virtual Printing
    We converted Windows Server into a Print server.

    What is Print Spooler ?
    Why do we need printer drivers ?

    recap yesterday's session:
        We understood print architecture
        learned about printer drivers
        learned about spooler service
        installed print service role
        opened print management console

        we created the foundation of a real print server

    Today, we will learn: Virtual Printing

Learning Objectives
    Understand what a Virtual printer is
    Learn real-world use cases of Virtual printing
    Add Microsoft print to PDF printer
    Print a test document using virtual printer
    Understand print-to-file workflow

    This concept is heavily used in Enterprise.

Topic Introduction
    Does printing always require physical paper ? No

    Sometimes organizations want:
        Digital copies
        PDF documents
        File archives
        Email attachements

        Instead of printing on paper, we can print into a file.

        This is called: Virtual Printing

What is a Virtual Printer ?
    A software-based printer that create digital output instead of physical printing.
    Virtual printer is not a physical printer

    Save as PDF
    Save as XPS

    Normal Printer
        Document -> physical paper

    Virtual Printer
        Document -> PDF/ File/ Image

        No physical printer is required        

    Have you ever clicked "Save as PDF"
    This is virtual printing

    Examples of Virtual Printers
        Common virtual printers include
            Microsoft print to PDF
            Microsoft XPS Document Writer
            PDFCreator
            Adobe PDF Printer

        These printers generate files instead of paper.

Use Cases
    Lets understand where companies use Virtual Printing

    Use Case 1 - Save Documents as PDF
        Instead of printing paper:
            Employee saves invoice as PDF
            Shares via email

            very common in offices

        
    Use Case 2 - Paperless Environment
        Many companies reduce paper usage
            Benefits:
                Saves Cost
                Environment friendly
                Easy storage

    Use Case 3 - Document Archiving
        Organizations store:
            Contracts
            Reports
            invoices

            as digital PDF files

    Use Case 4 - Secure Sharing
        PDF files can be:
            Password protected
            Shared securely
                PDF can be emailed, archived, password protected

        physical can be lost

    Use Case 5 - Cloud Workflows
        In cloud environments:
            documents are generated digitally
            stored in SharePoint, OneDrive etc.

    Use Case 6 - reduce printing cost
        What happens if company avoids unnecessary paper printing ?
            Saves money
            Saves paper

    Testing Print Infrastructure
        In training labs we use virtual printers because
            No hardware needed
            Easy setup
            Works on cloud VMs

        
Print Flow in Virtual Printing
    Application -> Driver -> Spooler -> PDF File

    Digital File Output  - file instead of paper 


Difference Between physical and Virtual printer
    physical Printer - paper, requires hardware, uses ink/toner, physical output
    virtual printer - digital file, software only, no ink required, pdf/ file output



Hands-On

Lab Goal:
    Today we will:
        Add Microsoft Print to PDF
        Verify printer
        Print test document
        Save PDF output

Step 1 - Connect to Windows Server VM
    Open Azure Portal
    Connect VM using : RDP [username/password] [ login successfully. ]

Step 2 - Open Print Management
    Open:
        Click Start
        Type: Print Management

        if already opened:
            Server Manager -> Tools -> Print Management
    
Step 3 - Verify Existing Printers
    Expand:
        Print Servers
            -> Your Server PRINT-SERVER-YOURNAME
                    Click -> Printers

    Check available printers.

Step 4 - Open Windows Settings
    Now we will verify Microsoft Print to PDF

    Click Start
    1. Open Settings
       Click Bluetoth & Devices
    2. Go to: Devices -> Printers & Scanners

    This is where Windows manages printers

Step 5 - Verify Microsoft Print to PDF
    Check if Microsoft Print to PDF already exists.
    usually enabled by default.

Step 6 - Enable Feature (IF Missing)
    If not visible - enable it
        some servers may not have this feature enabled
            1. Start
            2. Seach: Turn Windows features on or off

            Open Control Panel
            Go to: Programs -> Turn Windows Features on or off

            3. open it
            4. scroll down and find "Microsoft print to PDF"
            5. Tick checkbox   enable checkbox
            6. Click Ok
            wait for installation


Step 7 - Set as Default Printer (Optional)
    Go back to Printers and Scanners
    Click: Microsoft Print to PDF
    Click: Set as Default

    Default printer is automatically selected during printing

Step 8 - Create Test Document
    Right Click Desktop
    OR Open Notepad

    Type: TestPrint, Hello Enterprise Printing Lab
            This is my first virtual printing practical

    Save: Myfile.txt

Step 9 = Print Test Document
    Notepad
    File -> Print

    Printer Selection Opens

    Select Microsoft Print to PDF
    Click: Print

Step 10 - Save PDF File
    System now asks:
        Save Print output as : 
            Choose Location: Desktop
            File Name: TestPrint.pdf
            Click Save    

        PDF Created successfully

Step 11 - verify output
    Open Desktop
    Double click : TestPrint.pdf

Congratulations - you performed virtual printing successfully.    


Step 12 - Observe Print Queue
    Open: Print Management
    Observe:
        Queue processing
        Print job handling

    Right Click on Printer
        Open Queue
            - Send print command from notepad
            - you will see jobs in the queue
        
    What happens internally ?
        Application sends job

    Driver converts Data
        printer driver converts documents into printer-readable format

    Spooler stores job

    Queue processng
        Spooler sends jobs one-by-one to printer

    Job Completion
        After successful printing. Job disappers from queue


    From the Queue
        Pause Printing

        Job
        Doc1     paused

    Resume Printing

    Print Spooler acts like: Traffic COntroller
        receives jobs, stores jobs, maintins order, 
        sends jobs sequentially, removes completed jobs        
    
    Where print spooler service exists ?
        Win + R
        services.msc
        Print Spooler: Running

        If Print Spooler Stops: Printing stops
        Fix: Restart Print Spooler Service
             RC on Print Spooler -> Click Restart
             Clears temporary issues
             Common admin Troubleshooting step
        

    What is Difference Between physical and virtual printer ?
    Why companies use PDF printing ?
    Did spooler still work in virtual printing ? Yes


Troubleshooting Section
    Issue 1 - Microsoft Print to PDF Missing
        Enable Windows Feature

    Issue 2 - Print Button Disabled
        Select Printer properly

    Issue 3 - Printer Not Visible
        Restart Print Spooler
    
    Issue 4 - PDF Not Saving
        Choose Writable Folder

Recap
    We learned:
        Virtual Printing
        Enterprise use cases
        Microsoft Print to PDF
        Test document printing
        PDF output generation

    Print Queue helps:
        Manage multiple jobs
        Control printing order
        Prevent printer overload

    Print Spooler:
        Handles queue
        Processes jobs
        Essential for printing

Today we completed our first real printing practical completely
inside cloud - without any physical printer.        