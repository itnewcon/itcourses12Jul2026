Kubernetes Intro

Learning Objectives
    Understand Kubernetes basics
    Install Minikube
    Install kubectl
    Start Kubernetes cluster
    Run first pod

What is Kubernetes?
    Kubernetes is a container orchestration platform.

    Earlier we used Docker to run containers.

    But companies run:
        Hundreds of containers
        Multiple servers
        Auto scaling
        Load balancing

        Managing manually becomes impossible

        Kubernetes automates container management


What Kubernetes Does
    Starts containers
    Restarts failed containers
    Auto scaling
    Load balancing
    Rolling updates

    Docker = One shop
    Kubernetes = Entire shopping mall

Kubernetes Architecture
    Master Node → Controls cluster
    Worker Node → Runs containers

Term	    Meaning
Pod	        Smallest unit
Node	    Server
Cluster	    Group of nodes
Deployment	Manages pods
Service	    Exposes application


What is Minikube ?
    Minikube creates a local Kubernetes cluster on your machine.


What is kubectl?
    kubectl = command-line tool to interact with Kubernetes.

Hands-On
We will:

✔ Create EC2 server
✔ Install Docker
✔ Install Minikube
✔ Install kubectl
✔ Start Kubernetes cluster
✔ Deploy Nginx pod

Everything will happen on:

Amazon Web Services EC2 Linux server

OVERALL ARCHITECTURE

Your Laptop
↓ SSH
AWS EC2 Server
↓
Docker + Minikube + Kubernetes

PART 1 – CREATE EC2 SERVER
    STEP 1 – Login to AWS
        Open AWS Console.
        Search:
        EC2

        Click:
        EC2 Dashboard

    STEP 2 – Launch Instance
        Click: Launch Instance

    STEP 3 – Configure EC2
        Name: k8s-server

        AMI
            Select: ✔ Amazon Linux 2023

        Instance Type
            Select: t3.medium

            Important:
                Kubernetes needs more RAM than t2.micro.

        Key Pair
            Create/select key pair.
            Example: devops-key.pem

            Download it.

        Network Settings
            Click:   Edit Security Group

        Add these rules:
            Type	    Port
            SSH	        22
            HTTP	    80
            Custom TCP	30000-32767

            NodePort services use ports 30000–32767

        Click: Launch Instance

        EC2 Created



PART 2 – CONNECT TO EC2
    STEP 4 – Open Terminal
        Use:
            ✔ Git Bash
            ✔ PowerShell
            ✔ VS Code Terminal

    STEP 5 – Navigate to PEM File
        Example:
            cd Downloads

    STEP 6 – Set Permission (Git Bash)
        chmod 400 devops-key.pem

    STEP 7 – Connect SSH
        Replace PUBLIC-IP with your EC2 public IP.

        ssh -i devops-key.pem ec2-user@PUBLIC-IP
        SUCCESS

        You are now inside AWS server.

PART 3 – INSTALL DOCKER
    STEP 8 – Update Server
        sudo yum update -y
    STEP 9 – Install Docker
        sudo yum install docker -y
    STEP 10 – Start Docker
        sudo systemctl start docker
        sudo systemctl enable docker
    STEP 11 – Give Docker Permission
        sudo usermod -aG docker ec2-user
    STEP 12 – Logout & Reconnect
        Type:
            exit

        Reconnect SSH again.

    STEP 13 – Verify Docker
        docker --version
        Docker Installed

PART 4 – INSTALL kubectl
    STEP 14 – Download kubectl
        curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"

    STEP 15 – Make Executable
        chmod +x kubectl

    STEP 16 – Move to PATH
        sudo mv kubectl /usr/local/bin/

    STEP 17 – Verify
        kubectl version --client
        kubectl Installed

PART 5 – INSTALL MINIKUBE
    STEP 18 – Download Minikube
        curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
    STEP 19 – Install Minikube
        sudo install minikube-linux-amd64 /usr/local/bin/minikube
    STEP 20 – Verify
        minikube version
        Minikube Installed

PART 6 – START KUBERNETES CLUSTER
    STEP 21 – Start Minikube

        VERY IMPORTANT
        Run:
            minikube start --driver=docker
        What Happens?
            ✔ Kubernetes cluster created
            ✔ Docker used as backend
            ✔ Control plane starts

        SUCCESS MESSAGE

        Done! kubectl is now configured

PART 7 – VERIFY CLUSTER
    STEP 22 – Check Nodes
        kubectl get nodes
        Output
            minikube   Ready

PART 8 – CREATE FIRST POD
    STEP 23 – Run Nginx Pod
        kubectl run my-nginx --image=nginx
    STEP 24 – Check Pod
        kubectl get pods

    Output
        my-nginx   Running

PART 9 – EXPOSE APPLICATION
    STEP 25 – Create Service
        kubectl expose pod my-nginx --type=NodePort --port=80
    
    STEP 26 – Check Service
        kubectl get svc
    
    Example Output
        my-nginx   NodePort   80:31245/TCP

    Important:
        NodePort = 31245

PART 10 – OPEN WEBSITE
    STEP 27 – Open Security Group

        Go to EC2 → Security Groups

        Add inbound rule:

        Type	Port
        Custom TCP	31245

        Save.

    STEP 28 – Open Browser
        http://PUBLIC-IP:31245
        RESULT
            ✔ Nginx webpage visible
            ✔ Kubernetes working on AWS EC2

WHAT YOU BUILT
        ✔ AWS EC2 server
        ✔ Docker engine
        ✔ Minikube cluster
        ✔ Kubernetes pod
        ✔ NodePort service

COMMON BEGINNER ERRORS
        minikube start fails
            EC2 too small
                Use:
                    t2.medium
        
        Docker permission denied
            Run:
                sudo usermod -aG docker ec2-user

            Reconnect SSH.

        Website not opening
            Open NodePort in Security Group

FINAL SUMMARY
    ✔ Installed Kubernetes on AWS
    ✔ Used Minikube on EC2
    ✔ Created pod
    ✔ Exposed application
    ✔ Accessed Kubernetes app publicly