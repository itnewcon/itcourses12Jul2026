Linux Process & Services

Learning Objectives
    Understand what a process is
    learn foreground vs background jobs
    monitor running processes
    stop unwanted processes
    manage system services

What is a Process ?
    Whenever you open an application or run a command in linux, a process is created.

    Opening browser -> Process created
    Running python script -> process created
    Running Command -> Process created

    Each process has:
        Process ID (PID)
        Memory usage
        CPU usage
        Status (Running/ Sleeping/ Stopped)
    
    WhatsApp running -> Process
    Chrome running -> Process
    Music Player → Process

Foreground vs Background Jobs
    Foreground?
        Runs on terminal and blocks it
            python script.py  [ Terminal busy until process completes ]

    Background?
        Runs in background. Terminal free.
            python script.py &  [  & makes process background ]

    Job Control Commands
        Command	    Meaning
        jobs	    Show background jobs
        fg	        Bring job to foreground
        bg	        Send job to background


System Services
    Services are background programs that run automatically
        Web Server  -  8080
        Database Server - 3306
        SSH Server - 20 port

    Common Services Example
        nginx - Web server
        mysql - Database
        ssh - Remote login

Hands-On
    P1 -View Running Processes
        Step 1 - Open Terminal  / labEx
        Step 2 - Run
            $ ps

                Output Shows:
                    PID
                    Terminal  [ what terminal it is running on ]
                    Time  
                    Command

        Detailed Process List
            $ ps aux

            Shows:
                All users processes
                CPU usage
                Memory usage

    P2 - Real Time Process Monitor
        $ top
            Live process monitoring
            show CPU + Memory usage

            q exit
    P3 - Create Background Process
        $ sleep 100 &
            Runs in background
            Returns Job ID + PID

        Check background jobs
        $ jobs

    P4 - Kill a Process
        Find PID

        $ ps aux | grep sleep 

        Kill Process
        $ kill PID

            kill 1234

        Force killing
            kill -9 PID

    P5 - Service Management
        Check Service Status
           $ systemctl status ssh    [ status stopped, running]
        
        Start Service
           $ sudo systemctl start ssh
        
        Stop Service
           $ sudo systemctl stop ssh

        Restart Service
           $ sudo systemctl restart ssh            

        Enable Service at Boot
           $ sudo systemctl enable ssh

Practice Task
    Start a background process
    Check process list
    Kill the process
    Check SSH service status

Today we learned:

    What processes are
    Foreground vs background execution
    How to monitor system using top
    How to stop processes safely
    How to manage services using systemctl    