What is Git
Why CI/CD is needed
How ADF works with GitHub
Publish vs Live mode
Basic deployment understanding

Without Git:
    One developer changes pipeline
    Another developer overwrites it
    Project becomes messy


With Git + CI/CD:
    Every change is tracked
    Multiple developers can work safely
    Deployment becomes automatic

With Git:
    Version history
    Team collaboration
    Rollback possible
    Safe deployment

What is Git?
    Git = Version Control System
    Git tracks every change in project files

    What is GitHub?
        Website to store Git repositories online
        Examples:
            GitHub
            Azure Repos

    What is CI/CD?
        CI = Continuous Integration
        Developers continuously add code

        CD = Continuous Deployment    
        Automatically deploy changes

        Developer Change → Git → Publish → Deploy


PART 2 — Create GitHub Account
    STEP 1 — Open GitHub
    STEP 2 — Create Account
        Fill:
            Email
            Password
            Username    

PART 3 — Create Git Repository
    New Repository   
    Fill:
        Repository Name → adf-project-demo
        Public → Yes

        Empty Git repository created

PART 4 — Open Azure Data Factory
    STEP 4 — Open Azure Portal

    Step 5 - Open Data Factory
        Open your ADF
    
    Step 6 - Launch Studio

Part 5 - Connect ADF with GitHub
    Step 7 - Open Manage

    Step 8 - Git Configuration

    Step 9 - Configure Repository
        Select : GitHub

        Repository: adf-project-demo
        collaboration branch: main
        root folder: /

        Click: Apply

        ADF connected to GitHub

Part 6 - Understand Live vs Git Mode
    Live Mode
        Actual production pipelines

    Git Mode
        Development Area

    Git Mode = Draft
    Live Mode = Final Production

Part 7 - Create pipeline in Git Mode
    Step 10 - Go to Author
        Create new pipeline
    
        Git_Test_Pipeline

    Step 11 - Add Activity
        Set Variable Activity
    
    Step 12 - Save
        Save All

    Pipeline is saved in Git
    Not yet in live production

Part 8 - Publish Changes
    Click: Publish Automatically
    Now pipeline moves:
        Git -> Live Production

Part 9 - Check GitHub
    Step 14 - Open GitHub Repository
        Refresh repository

    You will see:
        pipeline JSON files
        datasets
        linked services

    ADF stores pipelines as: JSON configuration files

Part 10 - Branching
    What is Branch ?
        Separate working Area

        main        production
        dev   development
        test        testing

        main kitchen = production
        practice kitchen = dev branch

Part 11 - CI/CD Concept
    Withoug CI/CD
        developer manually copies pipelines

    With CI/CD
        GitHub -> Auto Deploy -> Production

Part 12 - ARM Templates
    ADF generates ARM TEmplates [ these are deployment files]
    used for moving project to another environment
    Dev -> Test -> Production

    Developer → GitHub → Publish → ARM Template → Production

What happens when Publish All is clicked?
Changes move from Git mode to Live mode





