Introduction + Setup + First Automation

Concepts:
    What is Automation Testing
    Why Tosca vs ( Selenium)
    Overview of Trecentis Tosca
    Tosca Architecture
    Tosca Commander UI

What is Automation Testing
    What do testers do manually ?
        Open application
        Enter data
        Click buttons
        Verify results
    
    Now imagine doing this 100 times daily

    That's where Automation Testing comes in.

    Automation means :
        We use tools to perform testing automatically instead of manually.
            Reusable
            Faster
            Saves Time

        Instead of manually testing login again and again we write it once -> tool runs it anytime.

Part 2 - Why Tosca (vs Selenium)
    Why not use Selenium ?

        Selenium :
            Requires coding (Java/ Python)
            More setup
            Maintenance is higher
            
        Tosca :
            scriptless (no heavy coding)
            easy for beginners
            faster test creation

            Tosca is developed by Tricentis
        
            Tosca focusses on model-based testing

        Which one sounds easier for you ?

Part 3: Overview of Tosca
    Tosca is an automation tool used for:
        Web testing
        API testing
        Mobile testing
        Enterprise apps (like SAP)

        Think of Tosca like this:
            Instead of writing code, we build tests using blocks

Part 4: Tosca Architecture
    TOsca has mainly:
        Tosca Commander (Main tool UI)
        Workspace ( Your Project )
        Modules (UI elements )
        TestCases (Your test steps) -> Building using blocks

        if blocks are reusable, do we need to create them again and again ? NO


Part 5: Tosca Commander
    Now lets look at the tool

    When you open Tosca Commander, you will see:
        1. Project Section
            Your workspace structure
        
        2. Modules Section
            Where UI elements are stored

        3. TestCases Section
            Where we create tests

        4. Execution Section
            Where we run tests
            

Hands-On
    Step 1: Install / Open Tosca    
        Use trial (30 days free)

    Step 2: Create Workspace
        Click: Create New Workspace
        Name: ToscaDemo
        Select Location -> Click OK

    Workspace = Your project folder

    Why do we need project structure ?

    Step 3: Explore Sections
        Modules Section
            This is where we store UI elements
                username field
                Password field

        TestCases Section
            This is where we create tests

        Executions Section
            This is where we run tests


            
