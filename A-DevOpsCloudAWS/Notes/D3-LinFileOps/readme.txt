Linux File Operations
    Understand files vs directories
    Understand basic text viewing in Linux
    Perform copy, move, delete Operations
    Read log files

Part 1 - Files and Directories
        Yesterday we learned how to create folders and files
           > touch file1.txt      [create a empty file]
           > mkdir devops         [ create a folder ]
        Today we will learn how to manage them like real DevOps engineers

            Hands-On 1: Create File, Append Data and View File

                    labex:project/ $ touch myfile.txt
                    labex:project/ $ ls
                    myfile.txt
                    labex:project/ $ cat myfile.txt
                    
                    labex:project/ $ echo Line 1 >> myfile.txt
                    labex:project/ $ cat myfile.txt           
                    Line 1
                    labex:project/ $ echo Line 2 >> myfile.txt
                    labex:project/ $ cat myfile.txt           
                    Line 1
                    Line 2
                    labex:project/ $ echo Line 3 >> myfile.txt
                    labex:project/ $ cat myfile.txt           
                    Line 1
                    Line 2
                    Line 3
                    labex:project/ $ echo Line 4 > myfile.txt
                    labex:project/ $ cat myfile.txt           
                    Line 4
                   

    What is a File ?
        File is Data Storage unit, can store text, code, logs, configs
            app.py
            config.yml
            log.txt
            index.html

    What is a Directory ?
        Directory = Folder that contains:
            Files and other directories

        Project/
            app.py
            config.yaml
            logs/

        DevOps Example:
            in real server:
                /var/log -> Application logs
                /etc -> Configuration files
                /home -> User files [ any new user added to system, /home/user]

            If server crashes -> First place DevOps checks -> LOG FILES


        Text Processing Basics
            In DevOps, we read logs daily.
                > head -n 5 file1.txt    // first few lines 
                > tail -n 5 file1.txt   // last fewe lines

                > tail -f file1.txt
                # This shows the last lines and keeps updating as new logs come in.

            Example log:
                server started
                database connected
                Error: Connection timeout

            Faster, works on remote servers, works on huge files.

Part 2 - Hands ON
    Ctr + Alt + T

    Command 1 - cp (Copy File)

        $ cp source destination

            create file
                $ touch file1.txt

            copy - same folder
                $ cp file1.txt file2.txt
            
            check:
                $ls
                    file1.txt
                    file2.txt

    Command 2 - mv (Move / Rename)
        Rename File
            $mv file2.txt renamed.txt

        
        Move File to Folder
                project
                    file1.txt
                    renamed.txt
                    backup/

            Create folder
                $mkdir backup
            
            Move File
                $mv renamed.txt backup/
            

    Command 3 - rm (Delete File)
        $ rm file1.txt  [ permenently deletes ]

        $ rm -r backup [ Delete Folder ]

        DevOps Use:
            Clean temp or old files

    Command 4 - cat (View File Content)
        Create File with Content
            $ echo "Hello DevOps" > demo.txt

        View Content
            $ cat demo.txt

    Command 5 – less (View Large Files)
        $ less demo.txt

        k -> Previous line
        Enter -> Next Line
        Space -> Next Page
        q -> Quit
        b -> previous page
        G -> Go to End of File
        g -> Go to Beginning of file


        DevOps Use
            Read huge log files.


    Command 6 – head (First Lines)
        head demo.txt
            First 10 lines [ Default ]

        head -5 demo.txt


            DevOps Use
            Check start of log file.


    Command 7 – tail (Last Lines)
        tail demo.txt

        Live Log Monitoring
            tail -f demo.txt

        DevOps Real Example
        Monitor live application logs.


MINI PRACTICE TASK
    Task 1
        mkdir project
        cd project
        touch app.log
        echo Server started > app.log
        cat app.log

    Task 2
        cp app.log backup.log
        ls
        
    Task 3
        head app.log
        tail app.log

REAL DEVOPS CONNECTION
    DevOps Engineers daily:
        ✔ Check logs
        ✔ Backup configs
        ✔ Remove temp files
        ✔ Monitor live errors

    Commands used daily:
        cat
        less
        tail -f

HOMEWORK
    Practice:
        cp
        mv
        rm
        cat
        less
        head
        tail

DAY 3 SUMMARY
    Today you learned:
        ✔ File vs Directory
        ✔ Text viewing basics
        ✔ Copy, Move, Delete files
        ✔ Log monitoring basics        