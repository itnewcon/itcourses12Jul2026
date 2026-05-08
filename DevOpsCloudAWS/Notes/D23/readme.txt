Git Basics

Learning Objectives
    Understand version control
    Install Git
    Create repository
    Use git init, add, commit, status
    Track file changes


What Git ?
    Git is a Version Control System.


You are working on a project.
    Day 1 -> Code version 1
    Day 2 -> Code version 2
    Day 3 -> Code breaks

    How do you go back ?

    Git helps you track changes and go back to previous versions.

Why Git is important ?
    Track code changes
    Work in teams
    Backup code
    Used in all companies

Basic Git Flow
    Working Directory -> Staging Area -> Repository

Install Git
    Git download

    Install -> Next -> Finish

Verify 
    CMD -> git --version




Go to github.com, create account, create repository (new folder)
    devops

                

Create Project Folder
    c:\git-project
    open this in VSCode

    Open Terminal
    git init
        it will start tracking folder


    Create file:
        index.html
            <h1>Hello Git</h1>

        in terminal:
            git status
                untracked files:index.html

    
            git add .
                add all files

            git status
                changes to be committed

            git commit -m 'First commit'
                1 file changed
                file saved in git history

    
            modify file
                index.html
                    Add one more line in it:
                        <p>Second Version</p>
                
            Check changes:
                git status

                modified: index.html

            Commit Again
                git add .
                git commit -m "Updated File"

            Created:
                Version 1
                Version 2
                
            Git is tracking both version




