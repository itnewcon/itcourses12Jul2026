Git Advanced
    Learning Objectives
        Understand merge conflicts
        Resolve conflicts manually
        Understand Pull Requests (PR)
        Work like real developers in teams

What is Merge Conflict ?
    Imagine 2 developers working on same file:
        Dev A -> Changes line 1
        Dev B -> Changes line 1

        When merging -> Git gets confused

        This is called merge conflict


What is Pull Request (PR) ?
    Pull Request = Request to merge code into main branch.
    
    Developers don't push directly to main.

    They:
        Create branch
        Make changes
        Raise PR
        Team reviews
        Merge into main


HANDS-ON
    Create Project
        mkdir git-advanced
        cd git-advanced
        git init    

    Create File
        echo "Hello World" > file.txt
        git add .
        git commit -m "Initial commit"    

    Create Branch
        git branch feature1
        git checkout feature1                


    Modify File (Feature Branch)

        Edit: file.txt

        Change:
            Hello from Feature Branch
        git add .
        git commit -m "Feature change"

    Switch to Main
        git checkout main        

    Modify Same File (Main Branch)

        Edit:  file.txt

        Change:
            Hello from Main Branch
        git add .
        git commit -m "Main change"   

    MERGE (CONFLICT HAPPENS)
        git merge feature1                     

    What happened
        Both branches changed same line


Resolve Conflict
    Open file:
        file.txt
    
    You will see
        Hello from main branch

        Hello from feature branch

    Hello from Main + Feature


Final Commit
    git add .
    git commit -m "Resolved merge conflict"

    

