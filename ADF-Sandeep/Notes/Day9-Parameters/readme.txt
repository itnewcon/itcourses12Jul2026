Day 8 — Parameters & Dynamic Content
    Pipeline parameters
    Dataset parameters
    Global parameters
    Expressions & functions

Hands-on:
    Create dynamic file name pipeline

Outcome:
    Build reusable pipelines.


Till now, our pipeline were fixed (static)

    File name = sales.csv

In real companies:
    file name changes Daily
    folder changes
    table name changes

So we learn how to make pipelines flexible and reusable

Topics:
    Pipeline Parameters
    Dataset Parameters
    Global Parameters
    Expressions & functions
    Dynamic file name

What is Parameter ?
    Input value given to pipeline

    filename = sales_2025.csv

    now pipeline can change file dynamically


Pipeline Parameters
    1 - open Pipeline
        Author -> Open Pipeline

    2 - Add Parameter
        Click empty canvas
        Right side - Parameters tab
        Click + New

    Name -> fileName
    Type -> String
    Default Value -> sales.csv

    This pipeline will now accept file name dynamically

Use Parameter in Dataset
    Open Dataset (Blob)
        Click Blob Dataset
        Go to Parameters tab
        Click + New

    Fill:
        Name -> fileName
        Type -> String
    
Use Parameter in File Path
    Go to Connection tab
        In file name -> click add dynamic content
            @dataset().filename

        Dataset will now take file name from pipeline

    
Link Pipeline Parameter to Dataset
    Go to Copy Activity
        Click copy activity -> Source tab

    Set Parameter
        dataset parameters
        In filename -> Click dynamic content

        Write: @pipeline().parameters.fileName

    Pipeline -> Dataset -> File Path is now dynamic"



Current Date
    @utcNow()

Add Date
    @addDays(utcNow(),-1)

String Combine
    @concat('sales_',utcNow(),'.csv')

    This creates dynamic file names like:
        "sales_2026-0404.csv"




Hands-On
    File name changes dynamically

    Modify Parameter
    @concat('sales_',formatDateTime(utcNow(),'yyyyMMdd'),'.csv')

    sales_20260404.csv

    Click: Debug

    It will try read dynamic file

    Pipeline will now:
        Use dynamic file name
        No hardcoding
        reusable

What is Global Parameter?
    common value used across Pipelines




P1 - Basic Dynamic File Pipeline
    Create a pipeline that reads different files dynamically using parameters
        Create a pipeline : assignment_dyn_file
    Add Parameter:
        Name-> fileName

    Create dataset with parameter:
        Name -> fileName
    
    Use dynamic content:
        @dataset().fileName

    Pass pipeline parameter to dataset:
        @pipeline().parameters.fileName


