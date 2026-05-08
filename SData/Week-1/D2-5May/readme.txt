Last session:
    Understood enterprise printing concepts
    Learned on-prem vs cloud
    Logged into Azure
    Created our first Resource Group

    Today, we move from Theory to real Infrastructure.
    We are giong to create our first server in the cloud - 
    this will act as our print server later.

    What is Resource Group ?
    Why do we use cloud instead of on-prem ?

Learning Objectives:
    Understand what a Virtual Machine (VM) is
    Learn basics of Azure VM
    Understand networking and storage in simple terms
    Create your first Windows Server VM
    Configure RDP (Remote Desktop)
    Connect to your VM and access it

    this VM will act as our server.

Topic Introduction
    Do you need a physical computer to run a server ?
        Earlier -> YES
        Now -> NO

    Thanks to cloud computing, we can create computers inside the cloud.

    These are called: Virtual Machines (VMs)

What is Virtual Machine ?
    A computer running inside another computer (cloud)

    It behaves like a real system:
        Has CPU
        Has RAM
        Has storage
        Has OS

        We will create a windows server VM in Azure.        

    it it different from your laptop ?
    same concept, just hosted in cloud.

    physical server -> Virtual Machines (multiple)

    Note: One physical server can host multiple VMs - that's cloud efficiency

Azure Virtual Machine Basics
    In azure, a VM is a service that gives you:
        A virtual computer
        on-demand usage
        pay only for what you use

    When we create VM in Azure, we must choose:

    1. Image (Operating System)
        Example:
            Windows Server
            Linux

        We will use Windows Server, because we need it for print server.

    2.  Size (CPU + RAM combination)
        Small -> Testing
        Medium -> Training
        Large -> Production

        Free Tier Eligible
        We will use D2s v3 (2 CPU, 8GB RAM)-perfect labs

    3. Region
        This is where your VM is physically hosted
        Example:
            EAST US
            Central India
        
        Why choose nearest region ?
            Lower Latency
            Better performance

    
    4. Resource Group
        Container (we created yesterday)

        VM is: Renting a computer in the cloud.

    5. Networking Basics
        Now, how do we connect to this VM ?
        Through networking

        1. Virtual Network (VNet)
            Private network in Azure
            Like office network

            Subnet - smaller section

        2. Public IP
            Address to access VM from internet

        3. Port
            Communication channel
            RDP use Port 3389

        4. NSG (Firewall) - security rules

        To connect to server we use RDP (Remote Desktop Protocol)
        Your Laptop -> Internet -> Azure VM (via public IP)

    6. Storage Basics
        Every computer needs storage
        Every VM needs disk to store OS and Data
            In VM:
                OS is stored in disk - OS Disk
                Files are stored in disk  - Data Disk - Additional Storage

            Types:
                OS Disk -> where windows is installed
                Data Disk -> extra storage

        Disk ? Hard Drive of your cloud computer

        You can use Premium SSD for better performance.


Hands-On
    Goal: Now we will create a Windows Server VM and Connect to it.

    Step 1 - Go to Azure Portal
        https://portal.azure.com
        Login with your account

    Step 2 - Create Virtual Machine
        In search bar -> type Virtual Machines
        Click Virtual Machines
        Click Create -> Select Azure Virtual Machine

        Basic Details:
            Subscription -> Default
            Resource Group -> Print-Lab-RG
            VM Name -> Print-SERVER-01
            Region -> East US (Nearest One)
            Image -> Windows Server 2019/2022
            Size -> D2s v3
                    Click See all sizes
                    Choose basic (exampe: B1s or B2s)
                    Keep cost low for lab

        Authentication:
            Username -> azureprintadminaditya
            Password -> create strong password (most important note it down, sent email to yourself)

        Networking Setings:
            Public IP - auto create
            Public inbound ports -> Select RDP 3389 
                This allows remote connection

        Review and Create
            Click Review + Create
            Wait for validation
            Click Create

            Note: Now Azure is creating your server - takes 2-3 minutes.

        
    Open VM
        After deployment:
            Click Go to Resource
            You will see VM dashboard

            Note:
                Public IP
                Status: Running

            
    Connect using RDP
        Now we connect to VM
        
        Click Connect
        Select RDP

        Click Download RDP File
        Open downloaded file

        Click Connect
            Username - ?
            Password - ?

        Ok

    Inside VM
        you are now inside your cloud computer

        You will see:
            Windows Server Desktop

        This is your remote server.


What We Achieved Today
    Understood Virtual Machines
    Learned Azure VM basics
    Understood networking & storage
    Created Windows Server VM
    Configured RDP access
    Successfully connected to VM

You now have your own cloud server

Summary
    Quick recap:
        VM = computer in cloud
        Azure provides on-demand servers
        Networking connects your system to VM
        Storage holds OS and data
        RDP helps remote login

    This VM will be used for:
        Print server
        Active Directory
        Cloud printing


Excellent progress today.
    You have created your first real cloud server — this is a big step.
    From tomorrow, we will start configuring this server like a real enterprise system.
    If you have any issues connecting, let me know.


