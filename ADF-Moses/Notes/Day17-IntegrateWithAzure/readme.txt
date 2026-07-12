Integration with Other Azure Services

ADF + Azure Data Lake
ADF + Azure Databricks
ADF + Azure Synapse Analytics
Orchestrating Big Data Workloads

ADF itself is mainly: Orchestration Tool

Meaning:
    ADF mainly:
        Moves data
        Controls workflows
        Triggers other services

Service
    ADF     -   Manager
    Data Lake -  Storage Room
    Databricks  - Data Processing engine
    Synapse     - Data warehouse / Analytics


Final Flow we will Understand

    ADF (Reads file from Data Lake)

    ADF triggers Databricks notebook

    Databricks processes data

    ADF loads final data into Synapse

Part 1 - Azure Data lake 

    What is Data Lake ?
        large cloud storage for big data

    Blob Storage:
        Normal storage
    
    Data Lake:
        Big data optimized storage

    Why companies use Data Lake ?
        Because it can store:
            CSV
            JSON
            Parquet
            Logs
            TB/PB scale data

Create Data Lake

Day 14 Hands-On Project (Absolute Beginner • No Assumption)

Today we will build a REAL Azure architecture step-by-step.

FINAL PROJECT

We will create:

ADF → Read File from Data Lake
↓
ADF → Trigger Databricks Notebook
↓
Databricks → Process Data
↓
ADF → Save Output

🧠 WHAT YOU WILL LEARN

✔ Azure Data Lake (ADLS Gen2)
✔ Azure Databricks
✔ ADF + Databricks integration
✔ Running notebook from ADF

IMPORTANT

Databricks may require Azure credits/free trial availability.

👉 Even if Databricks creation is restricted, still follow steps for learning.



🟢 PART 1 — CREATE DATA LAKE (FROM ZERO)

STEP 1 — Open Azure Portal

👉 Go to:

Microsoft Azure Portal

STEP 2 — Create Storage Account

Search:

👉 Storage Accounts

Click:

👉 Create

STEP 3 — Fill Details
Field	Value
Resource Group	rg-day14-handson
Storage Account Name	day14storage12345
Region	nearest
Performance	Standard
STEP 4 — VERY IMPORTANT

Click:

👉 Advanced tab

Enable:

✔ Hierarchical namespace

🧠 IMPORTANT

This converts normal storage into:

Azure Data Lake Storage Gen2

Click:

👉 Review + Create → Create

⏳ Wait for deployment

🟢 PART 2 — CREATE CONTAINER
STEP 5 — Open Storage Account

After deployment:

👉 Open created storage

STEP 6 — Create Container

👉 Left menu → Containers

Click:

👉 + Container

Create:

salesfiles
🟢 PART 3 — CREATE SAMPLE FILE
STEP 7 — Create CSV File on Computer

Create file:

sales.csv

Paste:

id,name,amount
1,Amit,500
2,Rahul,300
3,Sneha,700

Save file.

STEP 8 — Upload File

Open:

👉 salesfiles container

Click:

👉 Upload

Select:

👉 sales.csv

🎉 File uploaded

🟢 PART 4 — CREATE AZURE DATA FACTORY
STEP 9 — Create ADF

Search:

👉 Data Factory

Click:

👉 Create

Fill:

Field	Value
Name	adf-day14-demo
Resource Group	same

👉 Create

STEP 10 — Launch Studio

👉 Open ADF

👉 Click:

👉 Launch Studio

🟢 PART 5 — CONNECT ADF TO DATA LAKE
STEP 11 — Open Manage

👉 Left menu → ⚙️ Manage

STEP 12 — Create Linked Service

👉 Linked Services → + New

Search:

👉 Azure Data Lake Storage Gen2

STEP 13 — Configure
Field	Value
Name	LS_ADLS
Storage Account	your storage

👉 Test Connection

👉 Create

🎉 ADF connected to Data Lake

🟢 PART 6 — CREATE DATABRICKS
STEP 14 — Create Azure Databricks

Search:

👉 Azure Databricks

Click:

👉 Create

STEP 15 — Fill Details
Field	Value
Workspace Name	dbworkspace-demo
Resource Group	same
Pricing Tier	Trial / Standard

👉 Create

⏳ Wait 5–10 minutes

🟢 PART 7 — OPEN DATABRICKS
STEP 16 — Launch Workspace

👉 Open Databricks resource

👉 Click:

👉 Launch Workspace

🟢 PART 8 — CREATE CLUSTER

(NO ASSUMPTION)

STEP 17 — Compute

👉 Left menu → Compute

Click:

👉 Create Compute

STEP 18 — Configure Cluster
Field	Value
Cluster Name	sales-cluster

Leave defaults.

Click:

👉 Create Cluster

⏳ Wait until status becomes:

Running
🟢 PART 9 — CREATE NOTEBOOK
STEP 19 — Workspace

👉 Left menu → Workspace

Click:

👉 Create → Notebook

STEP 20 — Configure Notebook
Field	Value
Notebook Name	SalesNotebook
Language	Python
Cluster	sales-cluster

👉 Create

🟢 PART 10 — ADD PYTHON CODE
STEP 21 — Paste Code
print("Processing Sales Data")
STEP 22 — Run Notebook

👉 Click:

▶ Run

🎉 Output:

Processing Sales Data
🟢 PART 11 — CONNECT ADF TO DATABRICKS
STEP 23 — Go Back to ADF Studio
STEP 24 — Create Linked Service

👉 Manage → Linked Services → + New

Search:

👉 Azure Databricks

STEP 25 — Configure
Field	Value
Name	LS_Databricks
Workspace URL	auto/select
Authentication	Managed Identity / Access Token
Cluster	sales-cluster

👉 Create

🟢 PART 12 — CREATE PIPELINE
STEP 26 — Author

👉 + → Pipeline

Rename:

Databricks_Execution_Pipeline
🟢 PART 13 — ADD DATABRICKS ACTIVITY
STEP 27 — Drag Activity

Search:

👉 Databricks Notebook

Drag to canvas.

STEP 28 — Configure Activity
Field	Value
Linked Service	LS_Databricks
Notebook Path	SalesNotebook
🟢 PART 14 — RUN PIPELINE
STEP 29 — Save & Publish

👉 Click:

✔ Save All
✔ Publish All

STEP 30 — Debug

👉 Click:

👉 Debug

⏳ Wait

🎉 SUCCESS

ADF triggered Databricks notebook.

🧠 FINAL UNDERSTANDING
WHAT HAPPENED?
ADF started pipeline
↓
ADF connected to Databricks
↓
ADF triggered notebook
↓
Notebook executed Python code
🏢 REAL COMPANY USE

Real companies use same architecture for:

✔ Big data processing
✔ Spark transformations
✔ Machine learning
✔ ETL pipelines

🎯 INTERVIEW QUESTIONS
Q1: Why use Databricks with ADF?

👉 “ADF orchestrates workflows, while Databricks performs large-scale Spark processing.”

Q2: What does ADF do in this integration?

👉 “ADF triggers and manages Databricks notebook execution.”

👍 YOU COMPLETED DAY 14 HANDS-ON 🎉

You now understand:

✔ Azure Data Lake
✔ Databricks
✔ Notebook execution
✔ ADF orchestration
✔ Real cloud architecture