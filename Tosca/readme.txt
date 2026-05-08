
Learning Objectives
    Understand what Tosca is and why it is used
    Understand model-based test automation
    Navigate Tosca workspace confidently
    Create your first test case
    Execute a basic automation test
    Understand real-time usage in projects


Introduction to Tosca
    What is Tosca ?
        Tosca is an automation testing tool developed by Tricentis

    Features:
        IT is scriptless automation - meaning you don't need strong coding skills.

    Why Companies use Tosca ?
        Faster test creation
        Easy maintenance
        Supports web, mobile, API, SAP

    Many large enterprises prefer Tosca because it reduces maintenance effort
    compared to tools like Selenium.

    What do you think is the biggest challenge in automation ?
    Maintenance? Coding ? Time?

Main Modules & What we Cover
    M1 : Tosca Basics
    M2 : Module Creation
    M3 : Test Case Design
    M4 : Test Execution
    M5 : Reusability and Maintenance
    M6 : Advanced Concepts


Hands-On

Step 1: Open Tosca Commander
    Project section
    Modules
    Test Cases


Step 2: Create Workspace
    Click on:
        New Workspace
        Give name: ToscaDemo

    Workspace = project folder

Step 3: Scan Application
    Now we will scan simple application:
        Open browser (Google / demo site)
        Click 'Scan Application' in Tosca
        Select elements:
            Username field
            Password field
            Login button

        This creates a module

Step 4: Create Test Case 
    Now:
        Go to TestCases
        Create new test case: Login Test

        Drag and drop module
        Enter values:
            Username: test
            Password: test123
        
Step 5: Execute Test
    Click Run
        Browser opens
        Steps executed automatically

    You just automated your first test case.

In real projects:
    We automate regression test cases
    Run them daily or in CI/CD pipelines
    Save hours of manual efforts

Conclusion
    What is Tosca
    How automation works without coding
    Create modules
    Built and executed test case


Automation is not about coding - its about logic and understanding application flow.

