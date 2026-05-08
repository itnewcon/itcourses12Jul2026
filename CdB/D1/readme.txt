Understand what CDP is
Explain cluster architecture
Identify key components


CDP stands for Cloudera Data Platform

It is an enterprise platform used to:
    Store massive data (Big Data)
    Process data
    Analyze data
    Secure and manage data

    Earlier we had Hadoop clusters,
    Now CDP is the modern version with cloud + security + governance.

    A complete ecosystem, not just Hadoop.

Part 2: CDP Core Components
    Now let's Understand the main components

    Cloudera Manager
        First and most important component: CM

        This is the brain of the cluster.
            Install services
            Start/stop services
            Monitor health
            Configure cluster

        In real projects, this is your main dashboar as an admin.

    Data Hub
        it is where your actual Hadoop cluster runs.

        It contains:
            HDFS
            YARN
            Hive
            Spark

    Data Lake
        It stores shared data and metadata

        It used for:
            Security policies
            Metadata storage
            governance

        It connects multiple clusters together.

Part 3: Cluster architecture
    We divide cluster into:
        Master Nodes
        Worker Nodes

    Master Nodes
        These control the cluster

        Examples:
            NameNode -> Manages HDFS metadata
            Resource Manager -> Manages resources.
            Hive Metastore

            if master fails -> Cluster is impacted.

    Worker Nodes:
        These actually do the work.

        DataNode -> stores data
        NodeManager -> runs jobs

        More workers = more power

    Master Node = Manager
    Worker Nodes = Employees

Deployment Types
    CDP can be deployed in two ways

    On-Premise
        Installed in company data center
    
    Cloud
        AWS
        Azure

Part 5 - Hands-On Setup

step 1 - Prepare Linux Machines
    1 Master Node
    2 Worker Nodes

    VirtualBox or VMware

step 2: Basic Configuration
    on all nodes:
        Install Java
        Configure hostname
        Enable passwordless SSH

        ssh-keygen
        ssh-copy-id user@node2

step 3: Install cloudera manager
    download cloudera manager and install on master node

        Open web UI
        Add cluster
        Add nodes
        Select services HDFS, YARN, Hive

step 4: verify cluster
    check all services are GREEN
    check nodes are healthy




Hadoop Cluster Setup on AWS

What You Will Build
    1 Master Node
    2 Worker Nodes
    Passwordless SSH
    Java + Hadoop installed
    Basic cluster ready

Create AWS account
    Login to AWS Console

Launch EC2 instances
    EC2 -> launch instance

    Create 3 Instances:
    Node Type	    Name	        Instance Type
    Master	        master-node	    t2.medium
    Worker 1	    worker1	        t2.medium
    Worker 2	    worker2	        t2.medium

Configuration
    OS: Ubuntu 22.04
    Key Pair: Create new (hadoop-key.pem)
    Storage: 20 GB
    Security Group:
    Allow: SSH (22)
    All traffic (for lab)

    Launch Instances
        After launch:  Copy Public IPs

Connect to EC2    
    chmod 400 hadoop-key.pem
    ssh -i hadoop-key.pem ubuntu@<MASTER_PUBLIC_IP>

Install Java (All Nodes)
    Run on ALL 3 nodes

    sudo apt update
    sudo apt install openjdk-8-jdk -y
    java -version

Set Hostnames
    On each node:
        sudo hostnamectl set-hostname master-node   # on master
        sudo hostnamectl set-hostname worker1       # worker1
        sudo hostnamectl set-hostname worker2       # worker2    

Update Hosts File
    On ALL nodes:
        sudo nano /etc/hosts

    Add:
        <MASTER_PRIVATE_IP> master-node
        <WORKER1_PRIVATE_IP> worker1
        <WORKER2_PRIVATE_IP> worker2        

Setup Passwordless SSH
    On Master Node ONLY:

        ssh-keygen -t rsa

        Press Enter for all prompts.  

    Copy key to workers:
        ssh-copy-id ubuntu@worker1
        ssh-copy-id ubuntu@worker2

        Test:

        ssh worker1
        ssh worker2          

Download Hadoop

On ALL nodes:
    wget https://downloads.apache.org/hadoop/common/hadoop-3.3.6/hadoop-3.3.6.tar.gz
    tar -xvzf hadoop-3.3.6.tar.gz
    mv hadoop-3.3.6 hadoop        

Configure Environment Variables

    Edit:  nano ~/.bashrc

    Add:
        export HADOOP_HOME=~/hadoop
        export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
        export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64

    Apply:
        source ~/.bashrc


Configure Hadoop (Master Node)

    Go to config folder:

        cd ~/hadoop/etc/hadoop
        core-site.xml
        <configuration>
        <property>
            <name>fs.defaultFS</name>
            <value>hdfs://master-node:9000</value>
        </property>
        </configuration>

        hdfs-site.xml
        <configuration>
        <property>
            <name>dfs.replication</name>
            <value>2</value>
        </property>
        </configuration>

    workers file
        nano workers

    Add:
        worker1
        worker2

Format NameNode
    hdfs namenode -format        

Start Hadoop Cluster
    start-dfs.sh
    start-yarn.sh


Verify Cluster

    Check processes:

    jps

    Expected:

    NameNode (Master)
    DataNode (Workers)
    ResourceManager
    NodeManager

Access Web UI
    Open browser:

    HDFS UI:

        http://<MASTER_PUBLIC_IP>:9870

    YARN UI:

        http://<MASTER_PUBLIC_IP>:8088    