Microsoft Azure Big Data
    So far, we explored,
        AWS (EC2, S3, EMR)
        GCP (BigQuery, Dataflow)

        Today, we move to the third major cloud platform:

        Microsoft Azure.
    

What is Azure ?
    Azure Microsofts cloud platform used for:
        Hosting applications
        Storing data
        Running big data workloads
        Machine learning and Analytics

    Azure allows us to build, deploy and manage applications in the cloud without
    owning servers.

Azure Architecture
    Azure architecture consists of:

    Regions
        Physical locations (like india, US, Europe)

    Resource Groups
        Logical containers for services

        Example:
            VM
            Storage
            Database
        
    
    Resources
        Actual services used

    Flow
        Region -> Resource Group -> Resources

    Think like:
        Region -> City
        Resource Group -> Building
        Resources -> Rooms


Comparison
    AWS         GCP                 Azure
    EC2         Compute Engine      Virtual Machines
    S3          Cloud Storage       Blob Storage
    EMR         Dataflow            HDinsight
    Redshift    BigQuery            Synapse




Azure Big Data Tools
    Tool 1: Azure HDInsight
        HDInsight is:
            Managed Hadoop and Spark service in Azure

        What it supports
            Hadoop
            Spark
            Hive
            Kafka

        
        Process large log files using Spark cluster.

    
    Tool 2: Azure Data Lake Storage
        Azure Data Lake is:
            Storage for huge datasets (structured + unstructured)

        Features
            Stores TBs/ PBs data
            High performance
            Used for analytics

        Store raw data -> process using Spark -> Analyze results


    Difference
        Features        HDInsight           Data Lake
        Type            Processing          Storage
        Use             Run Spark/Hadoop    Store big data
        Role            Compute             Data storage


Hands-on: Explore Azure Portal
    Understand Azure UI and Services

    Step 1 : Create Azure Account
        https://portal.azure.com

        Sign in using:
            Microsoft account

        Note:
            Free credits

    Step 2: Open Azure Portal
        Dashboard will open

        Explaination:
            Left Menu -> Services
            Top Search -> Find resources
            Dashboard -> Overview


    Step 3: Create Resource Group
        1. Search: Resource Groups
        2. Click: Create
            Fill:
                Name: my-resource-group

            Click Create

        Resource group created

    Step 4: Explore Services
        Search and Open: 
            Virtual Machines
            Storage Accounts
            HDInsight

        These are building blocks of Azure.
    
VM

    Login to Azure
    Open:

    https://portal.azure.com

    Login using Microsoft Account

Step 2: Open Virtual Machine
    In search bar, type:
        Virtual Machines

    Click Virtual Machines

Step 3: Create VM
    Create → Azure Virtual Machine

Step 4: Fill Basic Details
    Project Details
        Subscription: Default
        Resource Group: Click Create New
        Name: my-rg

    Instance Details
        

        Size:
            See all sizes -> Select B1s
            VM Name: my-vm
            Region: (India – closest to you)
            Image:Ubuntu Server 20.0

Step 5: Authentications
    SSH Public Key (recommended)

    Select:
        Generate new key pair
        Key name: my-key

    Save this file.

Review and Create

    Step 6: Connect to VM
        1:  Click VM
            Connect -> SSH  -> Connect

        2: Using Terminal
            ssh -i my-key.pem azureuser@<public-ip>

        3. echo "Hello azure vm"
            Hello Azure VM

    Step 7: Install Web server
        sudo apt update
        sudo apt install apache2 -y
        sudo systemctl start apache2
    
    Step 8: Access Website
        httP://<public-ip>

        Default Apache page will open

What You Just Did
Step	        Meaning
VM	            Created server
SSH	            Connected securely
Apache	        Installed web server
Public IP	    Access from browser

What we did achieve today:
    We created a virtual machine in Azure, 
    connected using SSH, and deployed a web server


1. What is Microsoft Azure?

A. Operating System
B. Cloud computing platform
C. Programming language
D. Database

2. Azure is developed by which company?

A. Google
B. Amazon
C. Microsoft
D. IBM

3. What is a Resource Group in Azure?

A. Storage system
B. Virtual machine
C. Logical container for resources
D. Programming module

4. Which Azure service is used to create virtual machines?

A. Blob Storage
B. Virtual Machines
C. Data Lake
D. HDInsight

5. What is the purpose of Azure Regions?

A. Security
B. Physical data center locations
C. Storage
D. Networking

6. Which of the following is Azure storage service?

A. EC2
B. S3
C. Blob Storage
D. Redshift

7. What is Azure HDInsight?

A. Storage service
B. Networking tool
C. Big data processing service
D. Monitoring tool

8. HDInsight supports which technologies?

A. Hadoop & Spark
B. HTML & CSS
C. Java & Python only
D. Excel

9. What is Azure Data Lake Storage?

A. Processing engine
B. Storage for big data
C. Programming tool
D. UI framework

10. Which service is used for storing massive datasets?

A. Virtual Machines
B. Data Lake
C. HDInsight
D. DNS

11. What is the default port used for SSH?

A. 80
B. 22
C. 443
D. 21

12. Which authentication method is recommended for Azure VM?

A. Password
B. SSH key
C. OTP
D. Email

13. What is the use of Public IP in Azure VM?

A. Internal communication
B. External access
C. Storage
D. Security

14. Which service is similar to AWS S3 in Azure?

A. Blob Storage
B. VM
C. HDInsight
D. Functions

15. Which Azure service is used for big data processing?

A. Data Lake
B. HDInsight
C. Blob Storage
D. Virtual Network

16. What is the main role of Data Lake?

A. Processing
B. Storage
C. Networking
D. Monitoring

17. What happens if port 22 is not enabled?

A. Website won’t open
B. SSH connection fails
C. Storage fails
D. VM stops

18. Which command is used to connect to VM?

A. ftp
B. ssh
C. telnet
D. ping

19. Which component organizes Azure resources?

A. Region
B. Resource Group
C. Subscription
D. All of the above

20. Which service is used to run Apache server?

A. Data Lake
B. Virtual Machine
C. HDInsight
D. Storage




1. What is Microsoft Azure?

Answer:
Azure is a cloud computing platform by Microsoft used to build, deploy, and manage applications and services through Microsoft-managed data centers.

2. What are the main services provided by Azure?

Answer:

Compute (Virtual Machines)
Storage (Blob Storage, Data Lake)
Networking
Databases
Big Data & Analytics
3. What is a Resource Group in Azure?

Answer:
A Resource Group is a logical container that holds related Azure resources like VMs, storage, and databases.

4. What is an Azure Virtual Machine?

Answer:
A Virtual Machine (VM) is a cloud-based server that allows users to run applications and operating systems without physical hardware.

5. What is Azure Region?

Answer:
An Azure Region is a geographical location containing data centers where resources are deployed.

6. What is the difference between Region and Availability Zone?

Answer:

Region: Geographic area (e.g., India, US)
Availability Zone: Isolated data centers within a region for high availability
7. What is Azure Data Lake Storage?

Answer:
It is a scalable storage solution for big data analytics that stores structured and unstructured data.

8. What is Azure HDInsight?

Answer:
HDInsight is a managed cloud service for running big data frameworks like Hadoop and Spark.

9. Difference between Data Lake and HDInsight?

Answer:

Data Lake → Storage
HDInsight → Processing
10. What is Blob Storage?

Answer:
Blob Storage is used to store unstructured data such as images, videos, and documents.

11. What is the use of Public IP in Azure VM?

Answer:
It allows external users to access the VM over the internet.

12. What is SSH?

Answer:
SSH (Secure Shell) is a protocol used to securely connect to remote machines (like Azure VMs).

13. What is the default port for SSH?

Answer:
Port 22

14. What is Azure Subscription?

Answer:
It is a billing and access boundary that groups Azure resources.

15. What is Azure Portal?

Answer:
A web-based interface used to manage Azure services.

16. What is Scalability in Azure?

Answer:
The ability to increase or decrease resources based on demand.

17. What is High Availability?

Answer:
Ensuring applications are always accessible with minimal downtime.

18. What is Load Balancer in Azure?

Answer:
It distributes traffic across multiple servers to improve performance and reliability.

19. What is the use of Storage Account?

Answer:
It stores data like blobs, files, queues, and tables.

20. What is the difference between IaaS, PaaS, and SaaS?

Answer:

IaaS → Infrastructure (VMs)
PaaS → Platform (App hosting)
SaaS → Software (ready-to-use apps)
