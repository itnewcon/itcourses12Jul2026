Session 1 – Enterprise Printing Overview
    Theory
        Enterprise printing ecosystem
        Business drivers: cost, security, compliance
        On-prem vs cloud printing

    Hands-on
        Azure login
        Resource Group creation
        Lab environment overview

Enterprise Print Management and Cloud Printing

1. We are going to learn how printing works in real enterprise environments.
large-scale, secure, and cloud based printing system.


2. Build your own lab environment using Microsoft Azure.

3. End of this training,
    - Set up a complete print environment
    - Manage printers centrally
    - implement security and cost control
    - work with cloud printing solutions

    We are going to start from absolute basics and bulding step by step.

Learning Objectives,
    By the end of today's session, you will:
        understand what enterprise printing is
        learn why companies care about printing (cost, security, compliance)
        understand the difference between on-premise vs cloud printing
        log into Azure for the first time
        create your first Resource Group
        understand your lab environment setup


How many of you have worked with printers in office?
Have you faced issues like printer not working, jobs stuck, or wrong printer selected ?

Part 1 - Topic Introduction 
    When you print a document, what happens?
        You connect your laptop -> send print -> printer printers

    But in a company with:
        500 employees
        50 printers
        Multiple departments

        Printing becomes complex
    
    That's where enterprise printing comes in.

Part 2 - Enterprise Printing Ecosystem
    user -> computer -> Network -> Print Server -> Printer

    user sends print command
    print job goes to print spooler
    stored in queue
    sent to printer

    In enterprises, this is not just 1 printer...

    100s of printers
    Multiple locations
    thousands of users
    different departments

    This becomes and ecosystem, not just printing ?

    What is Enterprise Printing ?
        Managing printers, users, and print jobs across an organization.

        Instead of everyone printing independently:
            Printers are centrally managed
            Access is controlled
            Usage is monitored

            One system controlling all printers in a company.

    What is Enterprise printing ecosystem ?
        Components:
            1. User (Employee)
                Sends print request
            
            2. Client Device
                Desktop/ Laptop
            
            3. Print Server
                Main Controller
                Manages print jobs

            4. Printer
                Physical Device

            5. Network
                Connects everything

            User -> Computer -> Print Server -> Printer

            This is called the print architecture

    Business Drivers (Why companies care)
        Why do companies invest in print management ?
            1. Cost Control
                Printing is one of the hidden costs in organizations
                Example:
                    Color print = expensive
                    Unnecessary printing
                    wasted paper

                What if someone prints 200 pages daily unnecessarily?
                    Company loses money.
                    for this, we use rules-based printing.

                printing is expensive
                Paper + Ink + Maintenance
                Companies track usage

            2. Security
                Imagine this, HR prints salary data... but forgets to collect it.
                What happens?
                    Data leak
                    Compliance issue

                Sensitive documents (salary, legal) 
                Unauthorized printing must be prevented
            
                Secure printing is print only when user is physically present.

            3. Compliance
                Industries must follow rules (banking, healthcare)
                printing must be tracked.
                who printed
                what printed

                This is called audit and compliance reporting.

                Company may restrict:
                    Color printing
                    Personal printing

    On-Prem vs Cloud Printing
        On-Premise Printing - Traditional Setup
            Everything inside company office
            Print server is local
            Works only in office network            

            Pros:
                Full Control
            Cons:
                Maintenance Required
                Not flexible
                Scaling issues            
        
        Cloud Printing - now modern approach
            Managed over internet
            No need for local servers
            Can print from anywhere
            No local server dependency

            User -> Cloud -> Printer

            Pros:
                Scalable - less hardware
                Remote access
                Less maintenance - easy management

            Cons:
                Requires Internet
                Depends on cloud provider

        In this course we will focus: Cloud + Hybrid printing using Azure.

        This is what we will build using Azure.


What we Achived Today:
    Today we have:
        Understood enterprise printing concept
        Learned printing architecture
        understood business importance
        compared on-prem vs cloud
        logged into Azure
        created first resource group
        Understood lab structure

    This is your foundation for the entire course.

What role will this server play ?
    Print Server
    Authentication
    Management

    This is not just a machine, this is our enterprise backbone


What is print spooler ?
    storing print jobs in a queue before sending them to the printer.

Why is cloud printing better ?
What is resource group ?

What are common printing protocols ?
    RAW (Port 9100)
    LPR/LPD
    IPP (Internet Printing Protocol)

Diff On-Prem and Cloud Printing

What is TCP/IP Printer ?
    A printer connected using IP address over network

What is SNMP in printing ?
    protocol used to monitor printer status like toner, errors et.

What is WMI ?
    Windows management instrumentation used to monitor system and printer health.

What is Secure Print ?
    Print job is released after use Authentication at the printer

What is Follow-Me Printing ?
    User can print from any printer after Authentication.

What is LDAP ?
    protocol used for Authentication with Directory services like Active Directory.

What are print rules ?
    policies like duplex printing, color restriction, quotas

What are common printing issues ?
    Printer not discovered
    Driver mismatch
    Print Queue stuck
    Network issues

