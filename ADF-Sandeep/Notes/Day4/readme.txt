Integration Runtimes (IR)

What we learned,
    We learned LS
    What are Datasets
    How ADF connects to data sources
    How to connect to Blob Storage
    How to preview data

Today we will learn a very important architecture component of Azure Data Factory IR.

Learning Objectives
    What is Integration Runtime
    Types of Integration Runtime
    Azure IR
    Self-hosted IR
    Managed VNet IR
    When to use each type
    Install self-hosted IR for hybrid scenarios

    how ADF securly move data between systems.

Part 1 - What is IR ?
    IR is the compute infrastructure used by ADF to move and transform data
    IR = Execution engine of ADF        

    It performs 3 major tasks:
        Data movement
        Data transformation
        Activity execution

    Without Integration Runtime, pipelines can not run

    Integration Runtime runs inside the cloud platform

    Blob Storage -> SQL Database

    Who actually copies the data
        IR perform the data movement

    Pipeline = Workflow
    LS = connection
    Dataset = DS
    IR = processing engine



    Note: if the file is moved using a pipeline in ADF then integration runtime performs the data movement.

    Pipeline - copy activity - IR - Blob Storage

    Simple Rule:
    Uploading Data - user uploads - storage handles It

    moving data using ADF - pipeline runs - IR moves data

    Pipeline - copy activity - azure IR - source db - target db

Part 2 - Types of IR
    Azure Data Factory provides 3 types if IR
    1. Azure IR
    2. Self-hosted IR
    3. Managed Virtual Network IR

    Azure IR
        default runtime provide by Azure
        it runs completely in the cloud

        Fully managed by Azure
        No installation required
        Automatic scaling
        Secure and reliable
        Supports cloud data sources

        Azure IR is used when source is cloud, destination is cloud
        Blob storage - azure SQL Database
        Data Lake - Synapse Analytics
        API - Azure Storage

        ADF pipeline
        Azure IR
        Move data between cloud services

Self Hosted IR
    it is installed on a local machine or on-premise server
    it allows ADF to connect to on-premise data sources

    Company db is inside office network:
        On-prem SQL server
        Local file server
        Private network

    Cloud cannot access these systems directly

    Install Self-hosted IR inside the network.

    Self-hosted IR acts like a bridge between cloud and on-premise systems.

    ADF -> Self-hoste IR -> On-premise Database 

    Used when:   Data is inside company network
                 Firewall restrictions exist
                 Hybrid cloud architecture

                 On-prem SQL Server -> Azure Data Lake
    
Managed Virtual Network IR
    Managed VNet IR provides secure private connectivity
    it runs inside a managed virtual network in Azure

    Key Features
        Enhanced Security
        Private endpoints
        No public internet exposure
        Enterprise-grade networking

    Use Cases:
        Used when :
            Security compliance required
            Private data environments
            Sensitive enterprise workloads

        Example:
            Secure financial data pipelines

        computers -> connected to -> company private network
        azure services -> connected to - Virtual network

        Normally, cloud services communicate through the public internet
        ADF -> Internet -> Database

        ADF -> Private VNET -> Database
        This prevents public internet exposure



Cloud -> Cloud - Azure IR
On-Prem -> Cloud - Self-Hosted IR
Highly Secure Cloud - Managed VNet IR


Hands-On

Install self-hosted IR

Step 1 - Open ADF Studio
    Go to ADF -> Launch Studio
    Manage -> IR ->  New  [ Select Self-hosted IR] -> Continue [ IR-SelfHosted-Training] -> Create

    Download IR Installer
        Express Setup
        Manual Setup 

        Choose Express Setup

    Install Runtime
        Accept license
        Click install
        Enter authentication key from Azure

        The runtime will register with your Data Factory

    Verify Connection
        ADF Studio - Status Running
        Now ADF can access your local machine
    
         
Part 5 — Concept Recap

Important architecture:

    ADF Pipeline
    ↓
    Integration Runtime
    ↓
    Execute activities and move data

    Types:

    Azure IR → Cloud connectivity
    Self-hosted IR → Hybrid connectivity
    Managed VNet IR → Secure cloud connectivity

Hybrid:
    Self-hosted IR reads local data
    Transfers to Azure storage
    Pipeline completes

    This is called Hybrid Data Integration.

Outcome:
    Understand Integration Runtime architecture
    Differentiate Azure IR, Self-hosted IR, Managed VNet IR
    Identify correct runtime for scenario
    Install Self-hosted Integration Runtime
    Understand hybrid data connectivity    

1 What is Integration Runtime (IR) in Azure Data Factory?

A) Data storage system
B) Compute infrastructure used to move and transform data
C) Database engine
D) Reporting tool    

2 Integration Runtime is responsible for:

A) Creating dashboards
B) Executing pipelines and moving data
C) Managing user accounts
D) Sending emails

3 Which company provides Azure Data Factory?

A) Google
B) Amazon
C) Microsoft
D) Oracle

4 How many types of Integration Runtime are available in Azure Data Factory?

A) 2
B) 3
C) 4
D) 5

5 Which Integration Runtime is used for cloud-to-cloud data movement?

A) Self-hosted IR
B) Azure IR
C) Managed VNet IR
D) Hadoop IR

6 Which Integration Runtime is installed on a local machine or server?

A) Azure IR
B) Managed VNet IR
C) Self-hosted IR
D) Cloud IR

7 Self-hosted Integration Runtime is mainly used for:

A) Web development
B) Connecting on-premise systems to cloud
C) Mobile app testing
D) Video processing

8 Managed VNet Integration Runtime provides:

A) High-speed internet
B) Secure private networking
C) File compression
D) Database indexing

9 Which component actually performs data movement in Azure Data Factory?

A) Dataset
B) Pipeline
C) Integration Runtime
D) Linked Service

10 In hybrid architecture (On-prem → Cloud), which IR is used?

A) Azure IR
B) Self-hosted IR
C) Managed VNet IR
D) Server IR