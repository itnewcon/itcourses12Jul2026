We learned AD users and groups
Create users
Created security groups
Added users into groups
Understood centralized access management


Today we connect AD with Printing

Learning Objectives 
    Understand printer Authentication
    Learn AD-based printer access Control
    Understand printer permissions
    Assign printer access using security groups
    Test user-based printer access
    Understand enterprise printer security

    This is how enterprise control printer usage

Should every employee access every printer ? NO
    HR Printer only for HR team
    Finance printer only for finance team
    Color printer restricted for management


So organization use: Active Directory-based Printer Authentication

What is printer Authentication?
    Printer Authentication means: controlling who can use a printer.

    Printer Authentication verfies whether user is allowed to use printer

ENTERPRISE FLOW
    User Login
        ↓
    AD Authentication
        ↓
    Group Verification
        ↓
    Printer Access Allowed/Denied    

Why Companies Use it
    Security    Prevent unauthorized printing (sensitive documents exist)
    Cost control    Restrict color printing (printing cost matters)
    Department isolation    Separate printers ( security policies exist )
    Compliance      Track users

Example:
    HR  -   HR-Printer
    Finance - Finance-Printer
    it  -   Admin Printer


What is AD-Based Access ?
    Printer permissions are controlled using Active Directory users and groups.

    Example:
        Group: HR-User
        Permissions: Access HR Printer
        Non-HR users: Access Denied

    
AD Groups in Printing
    Group
    HR-Users - HR Printer
    Finance-Users - Finance Printer
    IT-Admins   -  All Printers

What Happens Internally ?
    Windows checks:
        Logged-in user
        Group membership
        Printer permission

    Then:
        Allow print
    OR:
        Deny Access

Why important for PrinterLogic/ SAFEQ/ Equitrac
    All enterprise print solutions use:
        LDAP
        AD Authentication
        Group permissions

Why use groups instead of individual users
    200 employees need printer access.

    With groups:
        Add users to one group
        Assign printer once

Example:
    Printer: HR-Printer
    Allowed Group: HR-Users 
    Only HR employees can print

enterprise Benefits
    Better Security - Restricted access
    Eaiser management - Group-based control
    Cost control    -   Restrict expensive printers
    Compliance  -   Sensitive document protection

Hands-On
    What we will do
        Open Print Management
        Share Printer
        Configure printer permissions
        Assign AD security group
        Remove unauthorized access
        Test group-based printer Authentication

Hands - On practical

Lab Objective
    Create shared printers
    Create printer security groups
    Assign permissions
    Test Authentication printing
    
Lab Requirements
    Azure VM
    Windows Server Domain Controller
    AD Users and Groups
    Virtual Printer

Since we don't have physical printers, we will use: Microsoft Print to PDF
as enterprise shared printer

Part 1
    Step 1 - Connect to Server
        https://portal.azure.com

    Step 2 - Open VM
        Search: Virtual Machines

    STEP 3 — Open VM
        Example:
            LAB-PRINT-SERVER                                

    STEP 4 — Start VM
        If stopped:
        Click: Start

    STEP 5 — Connect via RDP
        Click:
        Connect → RDP

        Download RDP File

    STEP 6 - Login
        Use: COMPANY\john.doe

    Windows Server Opens


Part 2 - Install Virtual Printer
    Step 7 - Open Settings
        Win + I
    
    Step 8 - Open Printers
        Go to: Bluetooth and Devices -> Printers and Scanners

    Step 9 - Verify Microsoft Print to PDF
        Check whether printer exists
            Microsoft Print to PDF

        If not present
            Step 10-install feature
                Open Control Panel -> Programs -> Turn Windows Features on or off

             Step 11 - enable feature
                 Tick: Microsoft Print to PDF
                 Click: ON

        Virtual Printer Ready
Part 3 - Share Printer
    Step 12 - Open Printer Properties
        RC: Microsoft Print to PDF
        Click: Printer Properties

    Step 13 - Open Sharing Tab
        Click: Sharing

    Step 14 - Enable Sharing
        Tick: Share this printer

    Step 15 - Share Name
        Type: HR-Printer

        Click: Apply -> Ok

    Printer Shared

Create Printer Security Group
    Step 16 - Open AD Users and Computers
        Server Manager
            Tools
            Active Directory Users and Computers

    Step 17 - Open HR OU
        Expand:
            company.local
                HR

    Step 18 - Create Printer Access Group
        RC on HR OU :
        Click: New -> Group

    Step 19 - Group Name
        Type:   HR-Printer-Access

    Step 20 - Group Type
        Select: Security
        Click: OK

        Group Created

Part 5 - Add Users into Printer Group
    Step 21 - Open Group
        dbl click - HP-Printer-Access
    
    Step 22 - Open Members Tab
        Click: Members

    Step 23 - Add User
        Click: Add

    Step 24 - Enter Username
        Type: john.doe
    
    Step 25 - Validate
        Click: Check Names

    Step 26 - Click OK

Part 6 - Assign Printer Permissions
    Step 27 - Open Printer Properties Again
        RC: HR-Printer
        Click: Printer Properties

    Step 28 - Open Security Tab
        Click: Security

    Step 29 - Remove Everyone (OPtional)
        Select: Everyone
        Click: Remove

    Step 30 - Add HR Printer Group  
        Click: Add

    Step 31 - Enter Group Name
        Type: HR-Printer-Access

    Step 32 - Validate Group
        Click: Check Names

    Step 33 - Click Ok
        Goup added


    Step 34 - Assign Permissions
        Allow: Print, Manage documents
        Click: Apply -> Ok

    Printer Authentication Configured

Part 7 - Test Access
    Step 35 - Open New RDP Session
        company\john.doe

    Step 36 - Open Shared Printer    
        Win+R
        Type: \\PrinterServerMS

    Step 37 - Verify SHare printer visible
        HR-Printer

    Step 38 - Connect Printer
        dbl click printer
            Printer nstalled for user

    Step 39 - Print Test Page
         Notepad -> Print - HR-Printer
         Save PDF

Part 8 - Test Access Denial         
    Step 40 - Login as unauthorized user
        company\alice.smith
        