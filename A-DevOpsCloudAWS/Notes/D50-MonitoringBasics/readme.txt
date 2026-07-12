Monitoring Basics

Prometheus Setup
    Today we will learn:

What is Monitoring?
Why Monitoring is important?
What is Prometheus ?
Install Prometheus
Configure Prometheus
Monitor server metrics
View Metrics in Browser


What is Monitoring ?
    You have a production server:

    Website Running
        CPU Usage Increases
            Memory Becomes Full
                Application Crashes

    Without Monitoring:
        You don't know the problem
        Users complain first

    With Monitoring:
        Server
            Prometheus  
                Collect Metrics
                    Alert Admin

        Detect issues early
        Monitor server health
        Improve uptime

    What is Prometheus?
        Prometheus is an open-Source monitoring tool developed by the cloud
        native computing foundation

        It collects:
            CPU Usage
            Memory Usage
            Disk Usage
            Network Traffic
            Application Metrics

        Architecture
            EC2 Server
                │
                ▼
            Node Exporter
                │
                ▼
            Prometheus
                │
                ▼
            Web Dashboard


Learning Objectives
    Launch monitoring server
    Install Prometheus
    Install Node Exporter
    Configure Targets
    View Metrics


EC2 Instance - Prometheus Server
    Name: prometheus-server

    Configure Security Group
        Allow:
        Type	Port
        SSH	22
        Custom TCP	9090
        Custom TCP	9100

    SSH Access

CONNECT TO EC2

INSTALL PROMETHEUS
    sudo yum update -y
    sudo useradd --no-create-home prometheus

    cd /tmp
    wget https://github.com/prometheus/prometheus/releases/latest/download/prometheus-*.linux-amd64.tar.gz
    tar -xvf prometheus-*.tar.gz

    ls
    sudo mv prometheus-*/prometheus /usr/local/bin/
    sudo mv prometheus-*/promtool /usr/local/bin/

    prometheus --version

Prometheus Installed
    Create Directory
        sudo mkdir /etc/prometheus

    Create Config File
        sudo nano /etc/prometheus/prometheus.yml

        global:
            scrape_interval: 15s

            scrape_configs:

            - job_name: "prometheus"

                static_configs:
                - targets: ["localhost:9090"]

        Ctrl+O
        Ctrl+x

Start Prometheus
    Run Prometheus
            prometheus --config.file=/etc/prometheus/prometheus.yml


        Server is ready to receive web requests
        Leave terminal running.


OPEN DASHBOARD
      http://PUBLIC-IP:9090

    Prometheus Dashboard Appears

Install Node Exporter
    Open New SSH Session

    cd /tmp
    wget https://github.com/prometheus/node_exporter/releases/download/v1.9.1/node_exporter-1.9.1.linux-amd64.tar.gz
    tar -xvf node_exporter*.tar.gz

    sudo mv node_exporter*/node_exporter /usr/local/bin/


    node_exporter

    Listenning on 9100

    [ should not close this terminal ]
    Node Expoerter Running


Configure Prometheus Target
    Stop Prometheus
    CTRL + C

    Edit COnfig
       sudo nano /etc/prometheus/prometheus.yml 

        global:
            scrape_interval: 15s

            scrape_configs:

            - job_name: "prometheus"

                static_configs:
                - targets: ["localhost:9090"]

            - job_name: "node"

                static_configs:
                - targets: ["localhost:9100"]


        Save

    Restart Prometheus
        prometheus --config.file=/etc/prometheus/prometheus.yml

    VERIFY TARGETS
        Open Browser
            http://IP:9090

        Open Targets Page
            sTATUS -> Targets

            Prometheus UP
            Node UP

    Monitoring Active
        
Day 52 – Log Management

Hands-On

Application logs monitoring

Day 53 – DevSecOps

Hands-On

SonarQube
Trivy scan

Day 54–58 – Final DevOps Project

Project

Git → Jenkins → Docker → Kubernetes → AWS
Infrastructure via Terraform
Config via Ansible


VIEW METRICS
    Search CPU Metrics
        In Prometheus query box:
            node_cpu_seconds_total

        Click:
            Execute

    Search Memory Metrics
        node_memory_MemAvailable_bytes
        Execute.

    Search Disk Metrics
        node_filesystem_size_bytes
        Execute.

IMPORTANT COMMANDS
    Check Version
    prometheus --version

    Start Prometheus
    prometheus --config.file=/etc/prometheus/prometheus.yml

    Start Node Exporter
    node_exporter

    View Targets
    Status → Targets        