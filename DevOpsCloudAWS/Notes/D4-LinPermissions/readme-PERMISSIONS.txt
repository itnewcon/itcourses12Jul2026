LINUX PERMISSIONS & USERS

Learning Objectives:
    Understand Linux PERMISSIONS         o   g   o
    Understand read, write, execute     rwx r-- r--
        every file has read,write,execute
    Learn chmod command                 chmod g-x file1.txt
    Understand Linux users and groups
    Learn basic user management          useradd     grpadd
    Understand real DevOps security basics


Why Permissions Are Important
    Delete server files
    Change application code
    Access database passwords

    System would be unsafe

    Hence, linux permissions exist.

    Developers -> Can read logs
    Admins -> Can change configs
    Apps -> Can execute files

    Security = Permissions

Types of Permissions
    | Permission | Meaning |
    | ---------- | ------- |
    | r          | Read    |
    | w          | Write   |
    | x          | Execute |

Permission for Whom ?
    User (u)    -  File owner
    Group (g)   -   Group users       r--      rw-      full access - rwx
    Others (o)  -   Everyone else       r--      rw-      full access - rwx

    rwx  r-x   r--

    rwx - User   [ full access ]
    r-x - Group  [ no write permission ]
    r-- - Others [ no write, no executable]


Numeric permission 
    r   4
    w   2
    x   1

    777    -  user 7    group 7   others  7  -  777  -  rwx rwx rwx
    765    -  user 7    group 6   others  5  -  765  -  rwx rw- r-x
    746    -  user 7    group 4   others  6  -  746  -  rwx r-- rw-

    744    -  user all      group - only read       others-read
    7 meaning - rwx - 421 = 7    
    6 meaning - rw- - 42- = 6
    5 meaning - r-x - 4-1 = 5
    4 meaning - r-- = 4-- = 4

HANDS-ON
    Step 1 - Create File
        touch testfile.txt

        check permission:
            ls -l

            -rw- r-- r-- testfile.txt

        Command 1 – chmod (Change Permission)
            chmod 777 testfile.txt

            ls -l


            chmod 744 testfile.txt   
            rwx rwx rwx testfile.txt

        Give Read + Write Only
            chmod 666 testfile.txt

            ls -l
            rw- rw- rw- testfile.txt

        Give Read Only
            chmod 444 testfile.txt

        
        Never give 777 in production.


        Add Execute Permission
            chmod +x testfile.txt

        Remove Write
            chmod -w testfile.txt

        
    Check Current User
        whoami

    Create new user
        sudo adduser devuser

    Switch User
        su devuser

    exit user
        exit

    Delete user
        sudo deluser devuser

    


Task 1 – File Permission Practice
    touch devops.txt
    chmod 777 devops.txt
    ls -l

Task 2 – Secure File
    chmod 600 devops.txt
    Only owner can read & write.

Task 3 – Execute Permission
    touch script.sh
    chmod +x script.sh






