Linux, Networking and Dev Basics

Till now we learned:
    Data Engineering Basics
    Data Formats - CSV

    But today we learn something every Data Engineer must know:
        Linux + Networking + Git

    Let me ask:
        where do data pipelines run ?
            On servers = and most servers use Linux

PART 1: LINUX BASICS
    Linux is an operating system used in:
        Servers
        Cloud
        Big Data Systems

    Common Linux Commands
        Check current directory
            $ pwd

            output: /home/project/devops

        List files
            $ ls

        Change Directory [ create folder : mkdir devops ]
            $ cd devops

            navigate to users home directory
            $ cd ~

        Create file
            $ touch file1.txt
            Note: if my current directory is devops, then file1.txt created in devops            

        Create folder in devops
            $ mkdir data


        View file
            $ cat file.txt

        Write into file
            $ echo Hello >> file.txt

        View file
            $ cat file.txt

        Delete file
            $ rm file.txt  

        Which command shows current location? pwd


    Hands-on:
        Open terminal and run:
            mkdir demo
            cd demo
            touch test.txt
            ls    

Part 2 - SSH and Ports
    SSH (Secure Shell)
        SSH is used to:
            connect to remote server
            AWS - EC2 Virtual Machine - Server - Ubuntu/Amazon Linux

        Windows: download gitbash and Install
        $ ssh user@server_ip_public  

        Like remote control for computer


    Ports
        Port = Door for communication
        22 -> SSH
        80 -> HTTP
        443 -> HTTPs

        Which port is used for SSH ? 22

Part 3 : Processes vs Threads
    Process Hotel
        Threads - units or parts of it that run Independently
            e.g. kitchen

    Process ShoppingMall
        multiple shops - Thread

    Programs don't run directly, they run as:
        Processes and Threads

    Process ?
        Independent program

    Thread ?
        Part of a process

    Process = Restaurant
    Threads = Waiters

    Process         Thread
    Heavy           Lightweight
    Independent     Shared

    Which is faster ? Thread

PART 4: ENVIRONMENT SETUP
    Before coding, we need environment setup
        What is Environment
            Tools + software needed

            Example
                Python
                Java
                Spark
    
    Hands-on    
        Check Python:
            python --version
        
        Learning
            Always verify setup

Part 5: GIT BASICS
    Git is used for:
        Version control (tracking code changes)
            Creating project - working on feature 1, others working on different features
                               

        Like saving versions of file

    1. Download Git and Install with default settings
        Goto browser and search for git for windows
    Open CMD
        $ git --version

    2. Open Browser -> search github.com -> sign in with gmail
       username [ one word name username and remember password, 
       remember email used to sign in ]

    3. Download Visual Studio Code
       Create Project Folder - "myproject"
       Open this project folder in VSCode - File -> Open Folder
       
        $ git config --global user.name "itnewcon"
        $ git config --global user.email "kcc.vishal@gmail.com"

    Basic Commands
        git init
        git add .
        git commit -m "first commit"
        git branch -M main
        git remote add origin https://github.com/itnewcon/debatch.git
        git push -u origin main        



Mini Activity
    Task
        Create folder
        Add file
        Commit using Git
    
Q1

What is Linux? 
OS for servers

Q2

What is SSH?
Remote connection

Q3

Port 22 is used for?
SSH

Q4

Process vs Thread?
Independent vs lightweight

Q5

What is Git?
Version control

Today we learned:   
    Linux commands
    SSH & ports
    Processes vs Threads
    Environment setup
    Git basics

Now you are ready to:
    Work on real servers
    Deploy pipelines
    Manage code professionally                


Q1

Which operating system is commonly used in servers?

A. Windows only
B. Linux
C. macOS only
D. Android

Q2

Which command shows the current directory in Linux?

A. ls
B. cd
C. pwd
D. dir

Q3

Which command is used to list files in a directory?

A. pwd
B. ls
C. mkdir
D. rm

Q4

Which command is used to create a new folder?

A. touch
B. mkdir
C. ls
D. rm

Q5

Which command is used to create a file?

A. mkdir
B. touch
C. rm
D. cd

Q6

What does SSH stand for?

A. Secure Shell
B. System Shell
C. Server Shell
D. Secure Server Host

Q7

SSH is used to:

A. Delete files
B. Connect to remote server
C. Create database
D. Design UI

Q8

Which port is used for SSH?

A. 80
B. 443
C. 22
D. 21

Q9

Port 80 is used for:

A. SSH
B. HTTP
C. HTTPS
D. FTP

Q10

A process is:

A. A part of thread
B. Independent running program
C. A file
D. A folder

Q11

A thread is:

A. Independent program
B. Heavy process
C. Part of a process
D. Operating system

Q12

Which is lighter and faster?

A. Process
B. Thread
C. File
D. Port

Q13

Which command checks Python installation?

A. python check
B. python --version
C. python run
D. python init

Q14

Git is used for:

A. Designing websites
B. Version control
C. Data storage
D. Networking

Q15

Which platform is commonly used to host Git repositories?

A. Google Docs
B. Excel
C. GitHub
D. PowerPoint

