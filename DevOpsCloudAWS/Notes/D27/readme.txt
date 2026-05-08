CI/CD Concepts

Learning Objectives
    UNDERSTAND CI and CD
    Learn real DevOps workflow
    Draw CI/CD flow diagram
    Get introduction to Jenkins
    Understand automations pipeline

What is CI/CD ?
    Earlier developers used to:
        Write code
        Test manually
        Deploy manually

    This was slow and error-prone
    CI/CD automates everything.


    CI = Continuous INtegration
        Developers push code frequently
        Code is automatically built and tested.

        Code -> Build -> Test

    CD = Continuous Delivery
        Code is automatically deployed

        Build -> Deploy -> Production

    CI/CD pipeline flow
        Developer → GitHub → Build → Test → Deploy → Server


Hands-On
    CI-CD Flow

        [Developer]
            ↓
        [GitHub Repository]
            ↓
        [Jenkins Build]
            ↓
        [Maven Build]
            ↓
        [Test]
            ↓
        [Deploy to EC2]

    1. Developer : Writes Code    

    2. GitHub : Stores code online

    3. Jenkins : Automates

    4. Maven  : Builds Project

    5. Test : Checks code quality

    6. Deploy : Deploy to EC2 server

        ssh -i 
        
Part 3: Jenkins Intro
    What is Jenkins ?
        Jenkins is an open-source automation tool

        Jenkins is like a robot
        Whenever code is pushed:
            it builds code
            Runs tests
            Deploys automatically

    What Jenkins Does
        Pull code from GitHub
        Build using Maven
        Deploy to server

    Jenkins Workflow
        GitHub → Jenkins → Build → Deploy



step 1: Install Jenkins
    Download Jenkins from official site.

    Install like normal software.

    After Install:
        Open Browser:
            http://localhost:8080

        
step 2: unlock jenkins
    Enter Adminstritator Password

    [ Get password from ... Browser: 
       C:\Program Files\Jenkins\secrets\initialAdminPassword]

Step 3: install plugins
    Install Suggested Plugins

Step 4: Create First Job
    New Item

    First-Job

    Select: Freestyle Project

Step 5: Add Build Step
    Scroll -> Build -> Add Build Step:
        Execute Windows Batch Command

        Add:
            echo Hello CI/CD

Step 6 - Build Job
    Build Now
        Hello CI/CD


WHAT YOU JUST BUILT
    Basic CI/CD pipeline
    Jenkins job execution
    Automation concept        

SUMMARY
    CI/CD concepts
    Pipeline flow
    Jenkins basics
    Automation understanding    