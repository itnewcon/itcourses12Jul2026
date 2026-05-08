Session 2 - Creating First Data Factory

Yesterday we learned:
    What is Azure Data Factory
    ETL concepts
    Core components: Pipeline, Dataset, Linked Service
    Created Azure account and Resource Group

Today we are going to:
    Create our first Azure Data Factory
    Launch ADF Studio
    Explore the UI
    Create our first pipeline
    Debug and Publis integration
    You will understand how pipelines are created and executed.

Part 1 — Create Azure Data Factory Resource
    Step 0 — Before You Start
        Make sure:
        You have created an Azure Free Account
        You can log in successfully
        If yes, let’s begin 

    Step 1 — Open Azure Portal
        What to Do:
            Open your browser.
            Go to:
                https://portal.azure.com
            Login with your Microsoft account.

        What You Will See
            After login, you will see:
            Search bar at top
            “Create a resource” button
            Dashboard
            Menu on left side

            This is called the Azure Portal — where you create and manage all cloud resources.

    Step 2 — Click “Create a Resource”
        Look at the top-left area.
        Click:
            Create a resource

        This means you want to create a new Azure service.

    Step 3 — Search for Azure Data Factory
        In the search box:
        Type:
            Azure Data Factory
        Press Enter.

        You will see:
            Azure Data Factory (by Microsoft)
            Click on it.

    Step 4 — Click “Create”
        You will now see the ADF information page.
        Click:
            Create
        Now a configuration page will open.




    Step 5 — Fill Basic Details (VERY IMPORTANT)
        Now you must fill the required fields.
        Take your time here.
            1. Subscription
                Select your subscription.
                If you are using free account, it will show something like:

                Free Trial
                Pay-As-You-Go

                Just select the available one.

            2. Resource Group
                What is Resource Group?
                Resource Group = Folder that holds related Azure resources.

                What to Do:
                Click:
                    Create new

                Name it:
                    RG-ADF-Training

                Click OK.

                    Now your Data Factory will be created inside this group.

            3. Name (Very Important)
                Give your Data Factory a unique name.
                Example:
                    adf-training-yourname
                Important:
                    Name must be unique globally.
                    No spaces allowed.
                    Use only letters and numbers.

                Example:
                    adftrainingjohn

            4. Region

                Select the same region as your resource group.
                Examples:
                    Central India
                    East US
                    West Europe

                    Always keep region same to avoid extra latency and cost.

            5. Version
                Select:
                    V2

                Important:
                    ADF V2 is the modern version.
                    Never select V1.


    Step 6 — Review + Create
            Now click:
                Review + Create
                Azure will validate your settings.

            If everything is correct, you will see:
                Validation Passed 

            Click:
                Create

    Step 7 — Wait for Deployment
            Now Azure will start deploying.
            This takes around 1–2 minutes.

            You will see:
                “Deployment in progress…”
            
            Just wait patiently.

    Step 8 — Go to Resource
            Once deployment is complete:

            Click:
                Go to Resource

            Now you are inside your Data Factory resource page 
            Congratulations!

            You have successfully created your first Azure Data Factory.
            This is a big milestone for beginners.

    You:
        Created a Resource Group
        Created a Data Factory service
        Deployed it to Azure cloud
        Configured region and subscription
        You now have a working ADF instance ready for pipelines.


    What You Will See Inside ADF Resource
        Inside the resource page you will see:
            Overview
            Monitoring
            Access Control (IAM)
            Tags
            Diagnostic settings

        But the important button is:
            Launch Studio

        This opens the ADF development UI.
        (We will use that in next step.)

    You now officially own a cloud data integration service.    


Part 2 - Launch ADF Studio  

    Step 1 — Go to Your Data Factory Resource
        Open Azure Portal
            https://portal.azure.com

        In the search bar at the top, type:
            Data Factories

        Click Data Factories
        Click the name of the Data Factory you created

        Example:
            adf-training-yourname

        Now you are inside your Data Factory resource page.

    Step 2 — Click “Launch Studio”
        Look near the top area of the page.
        You will see a button:
            Launch Studio

        Click it.

    Step 3 — ADF Studio Opens
        After clicking:
            A new browser tab opens.
            It may take 10–20 seconds to load.

        Now you are inside:
            Azure Data Factory Studio

        This is where all development happens.

        What Is ADF Studio?
            ADF Studio is the visual development environment.
            Think of it like:
                VS Code for developers
                Excel for accountants
                Photoshop for designers

            ADF Studio is where Data Engineers build pipelines.


    What is ADF Studio
        it is the visual development environment
        VSCode for developers
        Excel for accountants
        Phtoshop for designers

        ADF Studio is where DE build pipelines

    Step 4 —Understand the ADF studio layout
        Home
            Welcome screen
            From here you can :
                Create pipeline
                Create dataset
                Create linked service
                Import templates

        Author (Most Important)
            This is the main development area
            This is where you:
                Create pipelines
                Create datasets
                Created linked services
                Create data flows
                Write logic


        Monitor
            Check pipeline runs
            Seeing success/failure
            Viewing error messages
            Debugging

            This is the control room
        
        Manage
            This is for:
                Linked services
                Integration runtimes
                Git configuration
                Triggers

                This is the configuration area

        Settings/ Extensions
            Advanced Configurations
            You won't use much for now.


        
    Step 5 — Click Author Tab
        Now click:
            Author (pencil icon)

        You will see:
            Factory Resources panel (left side)
            Pipeline design canvas (center)
            Properties panel (right side)


        What Is the Design Canvas?
            The large empty white area in the center:
            That is called the Canvas.
            This is where you:
                Drag activities
                Connect them
                Build workflows
            Right now, it’s empty.
            Soon, we will build your first pipeline here.



    Step 6 — Understand the Three Core Folders (Important)

        Inside Author tab, look at the left panel.
        You will see:
            Pipelines
            Datasets
            Data flows
            Linked services

        These match the core concepts we discussed earlier:
            Pipeline → Workflow
            Linked Service → Connection
            Dataset → Data structure

        Now you are seeing them practically.



    Azure Portal = Where you manage the service
    ADF Studio = Where you build pipelines
    They are different environments.

    You have now:
        Created ADF
        Opened ADF Studio
        Understood layout
        Located Author and Monitor sections

    You are officially inside the development environment.


    “If you want to create a pipeline, where will you go?”
    Answer: Author Tab

    “If you want to check pipeline status?”
    Answer: Monitor Tab


Part 3 - Create First Pipeline
    Now we create our first workflow.

    Pipeline = Workflow
    Workflow = Series of activities

    Right now, your data factory exists, but it does nothing
    We are going to create logic inside it.

    Step 1 - Go to Author Tab
        Inside ADF Studio:
            1. Click the Author tab
                Factory Resource
                Empty Canvas

                This is development area

    Step 2 - Create New Pipeline
        Click + 
        Select:
            Pipeline

        A new pipeline will open the canvas
        It will probably be named something like:
            Pipeline1

        
    Step 3 - Rename the Pipeline
        Under Properties
        Change the Name to:
            First_Test_Pipeline

        Press Enter.

        Pipeline is just a workflow container.
        Right now, it is empty.
        It does nothing.

        We need to add activities to make it useful.


    Step 4 - Add First Activity
        Now we add a simple activity just test execution

        Why wait activity?
            it is simple
            it does not require connections
            it helps us test execution
            it teaches how activities work

        How to add wait activity
            Look at the left side panel (Activities pane)
            Expand General
                Find - Wait
            Click and drag it
            drop it onto white canvas

            This is your first activity
        


    Step 5 — Configure Wait Activity
        Click on the Wait activity box.
        At the bottom panel, you will see its settings.
        Look for:
            Wait time in seconds
        Set it to:
            10

        This activity will wait for 10 seconds before completing.
            It doesn’t move data.
            It doesn’t connect anywhere.
            It simply pauses execution.

    What Just Happened?
        You created:

        Pipeline
        → With 1 Activity
        → That waits 10 seconds

        Even though it’s simple, you learned:
            How to create pipeline
            How to add activity
            How to configure activity

        This is foundation for everything else.

    Step 6 - Save the Pipeline
        Click:
            Publish All (top bar)
        Click: Publish

        This saves your pipeline to Azure
        If you don't publish, it won't execute


    Why this is important ?
        Before connecting to real data, we test:
            Can pipeline execute?
            Cant activity run ?
            Can we monitor it?

            This is called a smoke test.



Part 5 — Debug Pipeline 
    Now click:
        Debug
    Explain:
        Debug runs pipeline without publishing.
        It is like test mode.

        Go to bottom → Output tab
    You will see:
        Running
        Succeeded (after 10 seconds)

    Congratulations!
        You just executed your first pipeline.


Part 6 — Publish Pipeline
    Explain important concept:

    In ADF:
        Debug ≠ Publish

        Debug = Temporary test
        Publish = Save permanently

    Now click:
        Publish All

    Click Publish
    Now pipeline is saved.        

Part 7 — Monitor Pipeline Run

    Go to:
        Monitor Tab

    You will see:
        Pipeline run status
        Start time
        Duration
        Status (Succeeded/Failed)

    Click the run → See activity details.

        Explain:
        In real companies, Monitor tab is used daily to check production pipelines.    

Hands-On Exercise
        Create new pipeline
        Add Wait activity
        Debug it
        Publish it
        Check run in Monitor tab
        Walk around and help.

Important Concepts to Highlight

    Data Factory Resource is separate from Pipeline
    ADF Studio is development environment
    Author → Develop
    Monitor → Track
    Manage → Configure
    Debug = Test
    Publish = Save permanently        