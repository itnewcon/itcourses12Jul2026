Jenkins CI/CD

So far in our automation journey we have built a complete sel automation framework

We implemented,
    Sel WebDriver
    PyTest Framework
    DDT
    POM
    Logging and HTML Reports
    Git and GitHub integration

Imagine this situation in a real company environment.

Whenever developers push new code, the automation team must verify:
    1. Does the application still work?
    2. Did new code break existing functionality?

    Running tests manually every time is impossible.
    That is where CI/CD tools come into the picture.
    One of the most popular CI/CD tools used worldwide is: Jenkins

    Imagine a developer pushes code at midnight.
    Should the QA team wake up and run tests manually? NO

    Instead, automation tools run tests automatically.
    This process is called: Continuous Integration (CI)

What is CI/CD?

    CI/CD stands for:
        CI – Continuous Integration
        Developers frequently merge code into the main branch.
        Automation tests run automatically.

        CD – Continuous Delivery / Deployment
        Application automatically builds and deploys after successful testing.


What is Jenkins?

Jenkins is an open-source automation server used to:
    Build software
    Run automated tests
    Deploy applications
    Monitor CI/CD pipelines

Workflow in real companies:

Developer pushes code → GitHub → Jenkins triggers build → Selenium tests run → 
Report generated.

So instead of manual execution, everything runs automatically.    


Jenkins Pipeline Flow

Typical CI pipeline:

    Developer Push Code
            ↓
        GitHub
            ↓
        Jenkins
            ↓
    Run Automation Tests
            ↓
    Generate Test Report
            ↓
    Notify Team (Pass / Fail)



Step 1 - Install Java
    Jenkins requires Java
    Download java
    CMD > java --version

Step 2 – Download Jenkins
    Download Jenkins    
    Install jenkins normally

Step 3 – Start Jenkins
    After installation Jenkins runs on:
    http://localhost:8080

    Open this in browser.



Created and Run Project Locally

    python -m venv venv
    venv/scripts/activate
    python -m pip install selenium pytest pytest-html webdriver-manager
    pytest

Flow should be: 
Local Project → Push to GitHub → Jenkins pulls → Runs pytest → 
    Generates report


Final Project Structure:
    prj
    │
    ├── tests
    │   └── test_google.py
    │
    ├── reports
    │
    ├── requirements.txt
    ├── pytest.ini
    ├── .gitignore
    └── README.md

pip freeze > requirements.txt

pytest.ini -> This automatically generates reports in jenkins
    [pytest]
    addopts = -v --html=reports/report.html --self-contained-html
    testpaths = tests

Push it to Git





Connect Github to Jenkins auto trigger (webhook)
So every push runs tests automatically


What are we Building? 
    You push code -> github -> webhook -> jenkins -> runs pytest -> generate report

Prepare Jenkins
    1. Install Required Plugins
        In Jenkins:
            Manage Jenkins -> Plugins -> Install
                Git Plugin
                Pipeline Plugin
                GitHub Integration Plugin
                HTML Publisher Plugin

            
Step 1 — Open Jenkins
    Open browser:
    http://localhost:8080

Step 2 — Create New Job
    Click:
        New Item
        Name: selenium-job
        Select: Freestyle Project
        Click OK.


Step 3 — Connect GitHub
    Scroll to: Source Code Management
    Select: Git
    Paste: https://github.com/itnewcon/selpyjen.git
    Branches to Build: */main


Step 4 — Add Build Step
    Scroll to: Build Steps
    Click: Add Build Step → Execute Windows Batch Command
    IMPORTANT — Add This Command
        C:\Users\kccvi\AppData\Local\Programs\Python\Python311\python.exe -m pip install -r requirements.txt

        C:\Users\kccvi\AppData\Local\Programs\Python\Python311\python.exe -m pytest


    Explanation (Very Important)
        Command	            Purpose
        pip install	        install dependencies
        pytest	            run tests

Step 5 — Save Job
    Click: Save

Step 6 — Run Job
    Click: Build Now

Step 7 — View Output
    Click build number → Console Output

You should see:
    Collecting selenium
    Running pytest
    test_google.py PASSED

    FINAL RESULT

You achieved:
    ✔ Project pushed to GitHub
    ✔ Jenkins pulled code
    ✔ Jenkins created environment
    ✔ Tests executed automatically
    ✔ Report generated