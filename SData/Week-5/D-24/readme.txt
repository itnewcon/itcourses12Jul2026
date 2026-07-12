Cost Optimization

Azure Billing + Cost Optimization + Cost Estimation
    SNMP Monitoring
    WMI Monitoring
    Device Monitoring Tools
    Security and Compliance
    Print Policies
    Reporting & Analytics

    Today we will learn a very important topic:
    COST OPTIMIZATION IN AZURE

    IT Teams must also understand:
        Cost Management
        Budget Planning
        Resource Optimization
        Cloud Billing

Learning Objectives
    Understand Azure Billing Basics
    Learn how Azure VM Billing works
    Learn what generates Azure Costs
    Understand VM Pricing
    Learn cost Optimization techniques
    Stop Azure VMs correctly
    Estimate cloud costs
    Reduce unnecessary spending
    Learn common billing mistakes freshers make
    Understand enterprise cost-control strategies

Topic Introduction
    Suppose a company creates:
        100 VM
        20 Databases
        10 Storage Accounts

        and forgets about them

        Will Azure continue charging ?
        Yes

        Cloud resources cost money while running.
        This is why organizations focus heavily on:
        COST OPTIMIZATION

    Imagine you create 10 Azure VMs for practice and forget them running for one month.
    What happens? NO

Part 1 - What Creates Azure Costs ?
    Azure charges for:
        Virtual Machines    Yes
        Managed Disks       Yes
        Public IPs          Sometimes
        Storage             Yes
        Networking          Sometimes
        Snapshots           Yes

    Stopped VM same as Deallocated VM ?
    Shutdown.          Completely removed


    Common Billing Mistakes
        Forgetting VMs running
        Multiple unused disks
        Unused Public IPs
        Large VM Sizes
        Snapshots never deleted

    Cost Optimization
        The goal is:
            Reduce waste
            Control spending
            Improve efficiency
            Maximize business value

What is Azure Billing ?
    Azure Billing is Microsoft's pay-as-you go model
    You pay for resources you consume

    Example:
        Virtual Machines
        Storage
        Networking
        Databases
        Backup Services
        Monitoring Services

    VM - compute charges
    storage accounts - storage charges
    public ips - network charges
    database - database charges
    backup services - backup charges
    monitoring services - log and monitoring charges        


Azure Billing Terms
    Consumption     -   Resource usage
    Budget          -   Spending limit
    Forecast        -   Predicted cost
    Subscription    -   Billing container
    Pricing Tier    -   Cost level

    Which costs continue after VM deallocate ?
        Storage
        Disks
        Snapshots


Virtual Machine Costs
    VMs are usually the largest expense
    Azure charges for:
        CPU
        Memory
        Running time

    A VM running
    24 hours/day
    
    costs more than:
    8 hours/ day

VM States and Billing
    State
    Running     -       Charged
    Stopped inside OS  -  Usually still charged for compute allocation
    Stopped(Deallocated) from Azure - Compute charges stop
    Deleted  - No compute charges


What is Cost Optimization ?
    Getting maximum value at minimum cost

    Shut down unused VMs
    Remove unused resources
    Use smaller VM Sizes
    Monitor spending
    Use budgets

Why Cost Optimization Matters
    Lower Cloud bills
    Better resource utilization
    Financial Control
    Easier Budgeting
    Management approval

Azure cost Management
    Azure provides tools for:
        Cost Analysis
        Budget creation
        Spending alerts
        Forecasting
        Recommendations

Features:
    organizations can see:
        Daily spending
        Monthly spending
        Resource-wise spending
        Department-wise spending


Resource Tags
    Print Server - Production
    Test VM      - Lab
    HR Server    - HR

    Tags help identify costs

Cost Optimization in Printing Environment
    Our print environment contains:
        Print Server VM
        Windows 11 Client VM
        Storage
        Networking

    All consume Azure resources

Shut down labs after class
Delete unused resources
Use smaller VMs
Monitor monthly spending

Best Practices
    Stop unused VMs
    Remove unused disks
    Monitor billing
    Review resources monthly
    Create budgets
    Use cost reports

    
We will use existing VMs
    PrintServerMS
    Win11Client

Part 1 - Login to Azure Portal
    Step 1 - Open Browser
        https://portal.azure.com

Part 2 - Open VM
    Search: VM
    Open: PrintServerMS
          Win11Client

Part 3 - Understand Current State
    Observe:
        Status Column

    Examples:
        Running
        Stopped
        Stopped (Deallocated)

    Which state reduces compute cost ?
        stopped (deallocated)    


Recap
    Azure billing basics
    VM Costing
    Deallocation
    Budget Alerts
    Cost Analysis
    Pricing Estimation
    Optimization techniques
    Common Billing mistakes

how to avoid unnecessary cloud spending while managing azure resources effectively.


1. What is the primary goal of cloud cost optimization?

A. Increase VM size
B. Reduce unnecessary spending
C. Install more software
D. Increase storage

2. Which Azure resource usually generates compute cost?

A. Virtual Machine
B. Notepad
C. Paint
D. Browser

3. Which VM state stops compute billing?

A. Running
B. Stopped
C. Stopped (deallocated)
D. Restarting

4. Shutting down Windows from inside the VM always stops Azure billing.

A. True
B. False

5. Which Azure portal section helps analyze spending?

A. Device Manager
B. Cost Management + Billing
C. Task Scheduler
D. Registry Editor

6. Which term means predicted future spending?

A. Forecast
B. Snapshot
C. Subscription
D. Compute

7. What still costs money after VM deallocation?

A. Storage Disks
B. Snapshots
C. Public IPs (sometimes)
D. All of the Above

8. Which Azure tool helps estimate pricing before deployment?

A. Calculator App
B. Azure Pricing Calculator
C. Paint
D. Task Manager

9. Which VM size are you currently using in your lab?

A. D16
B. B2ms
C. A1
D. F64

10. Which action properly deallocates a VM?

A. Shutdown inside Windows
B. Stop from Azure Portal
C. Lock screen
D. Disconnect RDP

11. Which cost component usually remains after stopping VMs?

A. Compute
B. OS Disk
C. CPU Usage
D. RDP Session

12. What is a budget alert used for?

A. Install updates
B. Notify spending thresholds
C. Create VMs
D. Change password

13. Which percentage threshold was suggested for alerts?

A. 10%
B. 50%
C. 80%
D. 100%

14. Which Azure area shows daily and monthly cost trends?

A. Cost Analysis
B. Event Viewer
C. Services
D. Print Queue

15. Which billing concept refers to actual usage?

A. Consumption
B. Forecast
C. Snapshot
D. Firewall

16. Which resource may continue charging even when VM is stopped?

A. Managed Disk
B. Snapshot
C. Reserved IP
D. All of the Above

17. Which of these is a common beginner mistake?

A. Deallocating unused VMs
B. Forgetting running VMs
C. Creating budgets
D. Monitoring cost

18. Which section inside VM shows attached disks?

A. Monitoring
B. Networking
C. Settings → Disks
D. Extensions

19. Which section shows public IP details?

A. Networking
B. Identity
C. Security
D. Updates

20. Azure Budgets are mainly used for:

A. VM deployment
B. Spending control
C. Printing
D. Driver installation

21. If a VM runs fewer hours, cost usually:

A. Increases
B. Decreases
C. Remains same always
D. Doubles

22. Which date range helps analyze recent cost trends?

A. Last 30 Days
B. Last 1 Minute
C. Yesterday Only
D. BIOS Time

23. What does compute billing mostly depend on?

A. VM runtime
B. Wallpaper
C. Browser type
D. Username

24. Which action reduces unnecessary compute spending?

A. Keep VM always ON
B. Stop unused VMs
C. Increase RAM
D. Open more tabs

25. Which service creates spending notifications?

A. Budgets
B. Print Services
C. Active Directory
D. DNS

26. Which VM status confirms compute resources released?

A. Running
B. Updating
C. Stopped (deallocated)
D. Unknown

27. Why should students learn cloud cost optimization?

A. Reduce waste
B. Avoid unexpected bills
C. Improve efficiency
D. All of the Above

28. Which cloud pricing factor affects cost?

A. VM Size
B. Running Hours
C. Storage Usage
D. All of the Above

29. Which of these resources may create hidden costs?

A. Unused disks
B. Snapshots
C. Public IPs
D. All of the Above

30. Cost optimization in enterprises mainly supports:

A. Lower expenses
B. Better resource utilization
C. Budget control
D. All of the Above
