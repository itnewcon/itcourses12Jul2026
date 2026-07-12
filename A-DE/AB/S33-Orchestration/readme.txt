Orchestration Concepts
    What is Orchestration
    Why companies use orchestration tools
    What is DAG ?
    How scheduling works
    How real data pipelines run automatically

    Understand workflow automation
    Create a simple workflow manually
    Understand DAG dependency flow
    Understand scheduling concepts


Companies used to run scripts manually.
    Example:
        First run database backup
        Then run ETL script
        Then generate reports
        Then send email
    Everything was manual.

    Problems:
        Someone forgets to run step
        Wrong sequence
        Failure not detected
        No monitoring
        No retry
        No logs

    So companies started using orchestration systems.

What is Orchestration?
    Orchestration means:
        Managing multiple tasks automatically in proper order.

    System automatically manages:
        order
        dependencies
        retries
        timing
        monitoring

Food Delivery Workflow:
    Order received
    Restaurant prepares food
    Delivery partner assigned
    Payment processed
    Food delivered

    Each task depends on previous task.

    This is orchestration.

Daily workflow:

    Extract data from database
            ↓
    Transform data
            ↓
    Load into warehouse
            ↓
    Generate report
            ↓
    Send email

If one task fails:
    next tasks should stop

This is orchestration logic.



Without Orchestration
    Manual execution:
        Employee logs into server
        Run script1
        Wait
        Run script2
        Wait
        Run script3
        Check logs

With Orchestration

Automated execution:
    2 AM automatically starts
            ↓
    Checks dependencies
            ↓
    Runs workflows
            ↓
    Retries failures
            ↓
    Sends alerts

    Benefits:
        Automation
        Reliability
        Monitoring
        Scheduling
        Scalability


Part 3 - DAG Concepts   
    DAG = Directed Acyclic Graph

    Directed
        Tasks move in one direction.
        Example:
            Task A → Task B → Task C

    Acyclic
        No loops allowed.

        Wrong:
            A → B → C → A

        This creates infinite loop.            


    Graph
        Tasks connected together.

            Example:

                Extract
                ↓
                Transform
                ↓
                Load

            This entire workflow is DAG.

DAG Real Example
    Download Sales Data
            ↓
    Clean Data
            ↓
    Generate KPI
            ↓
    Send Email

    Each box = task

    Connections = dependencies            

Hands-On DAG Simulation
    Goal
        We simulate orchestration manually using Python.        

    Step 1 - Create Folder
        Open folder in VSCode
    
    Step 2 - Create Python File
        wokflow.py

    Step 3 – Write First Workflow
        import time

        def extract_data():
            print("Extracting data...")
            time.sleep(2)
            print("Data Extracted")
        
        def transform_data():
            print("Transforming data...")
            time.sleep(2)
            print("Data transformed")


        def load_data():
            print("Loading data...")
            time.sleep(2)
            print("Data loaded")

        extract_data()
        transform_data()
        load_data()

    Step 4 - Run
        python workflow.py

        Output:
            Extracting data...
            Data extracted

            Transforming data...
            Data transformed

            Loading data...
            Data loaded

    This is simple orchestration.

        Sequence:

        Extract → Transform → Load

        Each task depends on previous task.            