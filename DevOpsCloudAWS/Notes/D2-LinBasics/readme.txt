LINUX BASICS - you are 50% ready for DevOps

OBJECTIVE OF DAY 2
    Understand what Linux is
    Understand Linux file system structure
    Know what Shell and Terminal are
    Execute basic linux commands

Part 1 - What is Linux?
    Today we start the backbone of DevOps — Linux

    Do you think Google, Facebook, Amazon servers run on Windows? No

    Most production servers run on Linux.

    What is Linux?
        An open-source operating system
        Secure and stable
        Used in servers, cloud, DevOps, cybersecurity

    Why Linux in DevOps?
        Cloud servers use Linux
        Docker runs best on Linux
        Kubernetes nodes are Linux
        Automation tools run on Linux

    Note? if you know Linux you are 50% ready for DevOps

Part 2 - Linux OS Overview
        Kernel - Brain of OS
        Shell - Command Interpreter
        File System - Stores data
        applications    

        User -> Shell -> Kernel -> Hardware

        When you type a command it goes to Shell -> Kernel -> Hardware

Part 3 - Linux File System
    Linux file system is different from windows.

        windows:
            c:\Users\Documents

        Linux:
            /home/user/docs


    Important Directories

        /       -> Root Directories         Terminal:  cd /   [ got to root directory ]
        /home   -> User Files               sudo useradd -m nandkishore    
        /etc    -> Configuration files      conf file changes
        /var    -> Logs
        /bin    -> Basic Commands       
        /tmp    -> Temporary files

        Note? In Linux everything is a file

Part 4 - Shell & Terminal
    is shell same as terminal ?
        Terminal = Application window
        Shell = Program that executes commands

        Bash is a shell : windows [ google gitbash for windows ]

        You open terminal, type commands, you are interacting with the shell.


Hands On
    Google - online linux terminal - labEx

    STEP 1: Open Linux Terminal
        ctr + alt + T

        Command 1: pwd (Print Working Directory)
            pwd - pwd shows your current location
            /home/ubuntu

        Command 2: ls (List Files)
            $ ls  
                shows files and folders in current directory

                ls -l [ detailed list ]

                ls -a [ hidden files ]

        Command 3: cd (Change Directory)  
            cd Documents

            Go back..
            cd ..

            Go to home:
            cd ~


        Command 4: mkdir (Make Directory)
            mkdir devops

            ls

        Command 5: rmdir (Remove Directory)
            rmdir devops
            ls
            Folder gone.    

        Command 6: touch (Create File)
            touch day2_readme.txt

            ls

Practice:
MINI PRACTICE ACTIVITY
    Task:
        Create folder:
            mkdir myproject

        Go inside:
            cd myproject

        Create 2 files:
            touch app.py
            touch readme.txt

        Check files:
            ls
            
        Go back:
            cd ..


labEx Screen
    labex:project/ $ pwd
        /home/labex/project
    labex:project/ $ ls
    labex:project/ $ mkdir devops
    labex:project/ $ touch practical1
    labex:project/ $ touch practical2
    labex:project/ $ ls
        devops  practical1  practical2
    labex:project/ $ ls -l
        total 0
        drwxrwxr-x 2 labex labex 6 Feb 20 21:05 devops
        -rw-rw-r-- 1 labex labex 0 Feb 20 21:05 practical1
        -rw-rw-r-- 1 labex labex 0 Feb 20 21:05 practical2
        rwx rw- r--
    labex:project/ $ 
    labex:project/ $ ls -a
        .  ..  devops  practical1  practical2
    labex:project/ $ cd devops
    labex:devops/ $ pwd
        /home/labex/project/devops
    labex:devops/ $ cd ..
    labex:project/ $ cd ~
    labex:~/ $ pwd
        /home/labex
    labex:~/ $ cd project/devops 
    labex:devops/ $ pwd
        /home/labex/project/devops
    labex:devops/ $ mkdir myproj
    labex:devops/ $ cd myproj 
    labex:myproj/ $ ls
    labex:myproj/ $ cd ..
    labex:devops/ $ ls
        myproj
    labex:devops/ $ rmdir myproj 
    labex:devops/ $ ls
    labex:devops/ $ touch file1.txt
    labex:devops/ $ ls
        file1.txt
    labex:devops/ $ rm file1.txt 
    labex:devops/ $ ls
    labex:devops/ $ 

Real DevOps Connection
    In real DevOps:
        Application files are stored in directories
        Logs are stored in /var/log
        Config files are stored in /etc
        Deployment happens inside folders

        So today’s commands are foundation.

Practice:
    ls
    cd
    mkdir test
    touch file.txt
    rmdir test

Summary:
    What is Linux
    Linux architecture
    Linux file system
    Shell vs Terminal    
    Basic Commands
    