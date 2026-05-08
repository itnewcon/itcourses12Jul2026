Shell Scripting

Learning Objectives
    Understand what shell scripting is
    Learn shell script structure
    Use Variables  [ addition, subtraction ]
    Use conditions [ finding greater]

    Create backup script [ take backup of a folder ]
    create a disk usage monitoring script

What is SS ?
    we were running one command at a time

    Run multiple commands automatically
    take backups daily
    monitor disk space automatically
    restart service automatically

    for this we use SS.

    A Shell Script is a file that contains multiple Linux commands executed together

    Instead of typing 10 commands daily
    we write them once in a script and run it.


What is a Shell
    Linux default shell is :
        Bash (Bourne Again Shell)

        When we write scripts, we usually use bash scripting

Structure of a Shell Script
    Every shell script has basic structure:

    nano myhelp.sh

    myhelp.sh
        #!/bin/bash
        # This is a comment
        echo "Hello World"

    NOTE:
        ctr+O -> Write out [ enter ]
        ctr + x -> exit

        > chmod +x myhelp.sh      [ make it executable ]
        > myhelp.sh     [tab key autocomplete file names ]

        Explain:
        #!/bin/bash -> tells system to use bash  
        #  -> comment line
        echo -> prints output


        Example:
            labex:project/ $ nano backup.sh
            labex:project/ $ cat backup.sh
            #!/bin/bash
            # This is a  comment
            echo "Hello World"
            labex:project/ $ chmod +x backup.sh 
            labex:project/ $ ./backup.sh 
            Hello World

    Note:
        Before running a script:
            Save file with .sh
            Give execute permission - chomod +x myhelp.sh
            Run script

LabEx
    Create folder - mybashfiles
    create/open with - nano myfirstscript.sh

    nano is editor - edit files
                