Data Quality and Monitoring

What is DQ ?
Data Validation
Alerts
SLA
SLO
Obervability

How companies ensure data is correct
How bad data is detected
How alerts are generated
How data pipeline performance is measured
How production data systems are monitored

Part 1 - Introducton

Daily sales report shows:
    Revenue = 50,00,000

CEO checks report
Later team discovers
    Actual Revenu = 35,00,000

Problem ?
    Bad data entered pipeline.
    Wrong business decisions happen

    This is why DQ is important

What is DQ ?
    Ensuring data is accurate, complete, consistent, valid and reliable

Good Quality Data
    OrderID	Customer	Amount
    101	    Rahul	    500
    102	    Priya	    700

    Everything looks correct

Poor Quality Data
    OrderID	Customer	Amount
    101	    Rahul	    500
    NULL	Priya	    -100 

    Problems:
        Missing OrderID
        Negative Amount

    Poor quality data

Why Data Qualit Matters ?
    Bad data causes:
        Wrong reports
        Wrong dashboards
        Customer issues
        Revenue loss
        Compliance problems

Part 2 - Data Validation
    What is Data Validation
    Data Validation means:
        Checking whether data follows expected rules

    For Orders Table:
        OrderID cannot be NULL
        Amount must be positive
        Email format must be valid
        Order Data required

    Example:
        Incoming Data:

        OrderID     Amount
        1001        500
        1002        -200

        Validation should reject: amout -200
        because amount can not be negative

Types of Data Validation
    1. Null Validation
    Check missing values
    Example:
        data = ["Rahul", "Priay", None]

        for value in data:
            if value is None:
                print("Null Found")

    2. range Validation
        Check value limits

        Salary = 50000
        if Salary > 0:
            print("Valid Salary")

        
    3. Format Validation
        Email:
            email = "user@gmail.com"

            if '@' in email:
                print("Valid Email")

    4. Uniqueness Validation
        No duplicate IDs

        Example:
            ids = [101, 102, 103]

            if len(ids) == len(set(ids)):
                print("No duplicates")

    
    Hands-On Project
        validation_demo.py

    orders = [
        {"id":1, "amount":500},
        {"id":2, "amount":-100}
    ]

    for order in orders:
        if order["amount"] < 0:
            print("Invalid Order:",order)



Part 3 - Monitoring
    What is Monitoring?
        Monitoring means:
            Continuously checking system health

        Pipeline:
            Source
                ETL
                    Warehouse
                        Dashboboard

            Is pipeline running?
            did job fail?
            is data delayed?
            is performance slow?
        
        Monitoring answers these.

    Real Monitoring Metrics

    Metric
    Job Status  -   Success/Failed
    Runtime     -   10 mins
    Records Processed   - 5 million
    Error Count -   2
    Data Freshness  - 5 mins old

Part 4 - Alerts 
    What is an Alert ?
        Alert means:
            Notification when something goes wrong

            ETL Job starts:
                2:00 AM

            Expected Finish:
                2:15 AM

            Actual: Failed

            Alert sent immediately

    Types of Alerts
        Failure Alert
            ETL Job Failed
        
        Data Quality Alert
            500 Null Values Found

        Delay Alert
            Pipeline Running Late

        Security Alert
            unauthorized access detected

    Hands-On

    records_processed = 0

    if records_processed == 0:
        print("Alert: No Records Processed")

    
Companies use:
    Email
    SMS
    Slack
    Microsoft Teams
    PagerDuty

Part 5 - SLA
    What is SLA ?
    SLA - Service Level Agreement
    Definition:
        Formal promise mad to customers or business    

    Business requirements:
        Daily Sales Report
        Must be available by 7:00 AM
    This becomes SLA

    SLA Example:
        Sales Report    -   By 7 AM
        Dashboard Refresh - Every Hour
        ETL Job -   Finish withing 30 mins

    SLA Violation
        Expected:
            7:00 AM

        Actual:
            8:30 AM

        SLA Broken

    Why SLA important ?
        Customer Trust
        Business Commitments
        Performance measurement

Part 6 - SLO
    What is SLO ?
        SLO = Service Level Objective

    Definition:
        Target used to achieve SLA

SLA ? Promise to customer
SLO ? Target for engineering team

Business SLA:
    Dashboard available 99.9% of time

Engineering SLO:
    System uptime target = 99.95%

    Team aims higher to meet SLA

SLA                         
    Customer promise 
    Business-facing
    Penalties possible
SLO
    Internal Target
    Engineering-facing
    No direct penalties

SLA:
    Report delivered before 7 AM

SLO:
    ELT Finishes before 6:30 AM

Part 7 - Obaservability
    What is obvservability ?
        understanding what is happening inside a system using data


Monitoring vs Observability
    Monitoring:
        Something failed

        ETL Job failed

    Obaservability:
        Why did it fail ?
        Database connection timeout

        There are 3 pillars

        1. Logs
            Detailed event records
            Example:
                Job Started
                Job completed
                Connection Failed

        2. Metrics  
            Numerical Measurements
            CPU = 70%
            Memory = 80%
            Records Processed = 100000

        3. Traces
            Track request journey
            API
                Database
                    Spark
                        Dashboard

        Real Observability Tools

        Tool
        Grafana     -   dashboards
        Prometheus  - Metrics


End to End Example
    Orders CSV
        PySpark ETL
            Data Warehouse
                Power BI Dashboard

    
    Qualit Checks:
        No nulls
        No duplicates
        Valid amount

    Monitoring:
        Job running

    Alerts:
        Failure Notification

    SLA:
        Dashabord ready by 7AM

    Obaservability:
        Root Cause Analaysis

    


Q1. What is Data Quality?
    Ensuring data is accurate, complete, consistent, and reliable.

Q2. What is Data Validation?
    Checking data against predefined rules.

Q3. What is Monitoring?
    Tracking system and pipeline health continuously.

Q4. What is an Alert?
    Notification generated when a problem occurs.

Q5. What is SLA?
    Service Level Agreement.
    Business promise regarding service quality.

Q6. What is SLO?
    Service Level Objective.
    Internal engineering target.

Q7. Difference Between SLA and SLO?
    SLA	SLO
    Customer commitment	Internal target
    Business-facing	Engineering-facing

Q8. What is Observability?
    Ability to understand system behavior and identify root causes.

Q9. Three Pillars of Observability?
    Logs
    Metrics
    Traces


Data Quality = Correct and reliable data
Validation = Checking data rules
Monitoring = Watching system health
Alert = Notification of problems
SLA = Promise to business/customer
SLO = Internal performance target
Observability = Understanding why issues happen
Logs = Events
Metrics = Numbers
Traces = Request journey through systems