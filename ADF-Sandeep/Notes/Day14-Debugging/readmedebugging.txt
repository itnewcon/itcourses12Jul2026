Monitoring and Debugging
    This is what companies actually expect you to know
    Not just building pipelines - but handling failures

Final Goal
    How to monitor pipeline runs
    How to check logs
    How to debug errors
    How to retry failed pipelines

Simple understanding
    Build pipeline -> Run -> Check Monitor -> Fix errors -> Run Again

Create Simple Pipeline
    Step 1 - Open ADF Studio
        Azure Portal -> Data Factory -> Launch Studio

    Step 2 - Create Pipeline
        Author + Pipeline
    
        Rename: Monitor_Test_Pipeline

    Step 3 - Add activity
        Drag:   Set Variable

    Step 4 - Save and Publish
        Save All
        Publish All

    Step 5 - Run Pipeline
        Click: Debug
        Wait for few seconds

    Step 6 - Go to monitor
        Click: Monitor - clock icon
        This is your control center

    You will see:
        Pipeline Name
        Run ID
        Status
        Start Time
        Duration

        Succeeded -> Success
        Failed -> Error
        In Progress -> Running

    Step 7 - Click your pipeline name
        You will see: activity runs

    Step 8 - Click activity Set Variable/ Copy
        You will see:
            Input
            Output
            Duration
            Error message



Simulate ERROR

    Step 9 - Create Error
        Go back to pipeline
        Add Copy activity

        Set WRONG Configuration:
            Wrong file name
            Wrong path

    Step 10 - Run Again
        Click Debug

    Step 11 - Go to Monitor
        Open failed pipeline
        Click failed activity
            File Not Found

    
    Fix Error
        Go back to pipeline
        Correct file name
        Run again

        Now Success

    Step 12 - Retry failed pipeline
        In Monitor:
            Click failed pipeline
            Click: Rerun

        