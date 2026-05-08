Learning Objectives
    Create GitHub account and Repo
    Connect Local Git to GitHub
    Push Code to GitHub
    Understand Branching

Git works locally on your system

But if your laptop crashes
you lose everything

GitHub solves this:
    Store code online
    Share with team
    Collaborate

Git vs GitHub
    Git
    Local Tool          Cloud Platform
    Version Control     Code hosting
    Works Offline       Works Online



Step 1 - Create GitHub Account
    Open browser
    Go to GitHub
    Click Sign Up
    Create account

Step 2 - Create New Repository
    New Repository
        Repo Name
        Public
        Create Repository

        You will see:

https://github.com/your-username/git-demo-project


STEP 3 – CONNECT LOCAL PROJECT TO GITHUB
    Go to your project folder
        cd c:\git-project

    Initialize Git
        git init
    
    Add Remote Repository
        git remote add origin https://github.com/your-username/git-demo-project.git
    
Step 4 - Push Code to GitHub
    Add files
        git add .

    Commit
        git commit -m "first commit"
    
    Push to GitHub
        git branch -M main
        git push -u origin main

    Go to GitHub -> Refresh

    Your code is now online

STEP 5 – MAKE CHANGES & PUSH AGAIN
    Edit file:
        index.html

    Then run:
        git add .
        git commit -m "Updated file"
        git push

GitHub updates automatically.



Branching:
    Branch = Seperate Version of Code

    Main branch = production code
    But we don't change it directly
    We create a branch, test changes, then merge


Create Branch   
    git branch feature1

Switch to branch
    git checkout feature1

Make Changes
    Edit fiel -> add:
        <p>Feature added</p>

Commit in Branch
    git add .
    git commit -m "feature added"

Push Branch to GitHub
    git push origin feature1

Local Code → Git → GitHub
           ↘ Branch → Feature Development    