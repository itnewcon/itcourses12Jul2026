Kubernetes Final Project

Microservices Application Deployment using Kubernetes

    Using:
        AWS EC2
        Kubernetes
        Docker
        Minikube
        HPA (Auto Scaling)
        Monitoring tools


Project Objectives
    Deploy microservices on Kubernetes
    Create deployments & services
    Configure ConfigMaps & Secrets
    Implement Auto Scaling
    Monitor application health
    Perform rolling updates
    Understand production architecture

PROJECT ARCHITECTURE
    Client Browser
        ↓
    NodePort Service
        ↓
    Frontend Pod
        ↓
    Backend API Pod
        ↓
    Database Pod                


TECHNOLOGIES USED
    Component	        Technology
    Frontend	        Nginx
    Backend	            Node.js
    Database	        MongoDB
    Containerization	Docker
    Orchestration	    Kubernetes
    Scaling	            HPA
    Monitoring	        Metrics Server



D1 - PROJECT SETUP
    Goal
        Setup Kubernetes environment.

    STEP 1 – Create EC2 Instance
        EC2 Configuration
        Setting	Value
        AMI	Amazon Linux 2023
        Instance Type	t3.medium
        Storage	20 GB
        Security Ports	22, 80, 30000-32767

    STEP 2 – Connect SSH
        From laptop terminal:
            ssh -i devops-key.pem ec2-user@PUBLIC-IP     

    STEP 3 – Install Docker
        sudo yum update -y
        sudo yum install docker -y
        sudo systemctl start docker
        sudo systemctl enable docker            

    STEP 4 – Docker Permission
        sudo usermod -aG docker ec2-user

        Logout and reconnect.

    STEP 5 – Install kubectl
        curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"

        chmod +x kubectl

        sudo mv kubectl /usr/local/bin/


    STEP 6 – Install Minikube
        curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64

        sudo install minikube-linux-amd64 /usr/local/bin/minikube

    STEP 7 – Start Minikube
        minikube start --driver=docker

    STEP 8 – Enable Metrics Server
        minikube addons enable metrics-server

    Environment Ready     

D2 - Deploy Database        
    Goal: Deploy MongoDB container.

    STEP 1 – Create MongoDB Deployment
        kubectl create deployment mongodb --image=mongo 

    STEP 2 – Verify Pods
        kubectl get pods

    STEP 3 – Expose MongoDB
        kubectl expose deployment mongodb --port=27017 --type=ClusterIP        

        Why ClusterIP?
            Database should remain internal.

    STEP 4 – Verify Service
        kubectl get svc

    MongoDB Ready


D3 - Deploy Backend API
    Goal
        Deploy backend microservice.

    STEP 1 – Create Backend Deployment
        kubectl create deployment backend-api --image=node

    STEP 2 – Expose Backend
        kubectl expose deployment backend-api --port=3000 --type=ClusterIP

        Backend accessible internally only.

    STEP 3 – Verify Pods
        kubectl get pods        

        Backend Ready

D4 - DEPLOY FRONTEND
    Goal
        Deploy frontend application.

    STEP 1 – Create Frontend Deployment
        kubectl create deployment frontend --image=nginx

    STEP 2 – Expose Frontend
        kubectl expose deployment frontend --type=NodePort --port=80

    STEP 3 – Verify Services
        kubectl get svc

    Example Output
        frontend   NodePort   80:31245/TCP

    STEP 4 – Open Security Group
        Go to AWS → Security Groups.

        Add:
        Type	    Port
        Custom TCP	31245            

    STEP 5 – Open Browser
        http://PUBLIC-IP:31245        

        Frontend Visible

D5 -  AUTO SCALING & MONITORING
      Goal
        Enable HPA and monitoring.     

    STEP 1 – Configure Auto Scaling
        kubectl autoscale deployment frontend --cpu-percent=50 --min=1 --max=5                 

    STEP 2 – Verify HPA
        kubectl get hpa        
        Output
            frontend   50%   1   5

    STEP 3 – Generate Load
        Open new terminal.
        Reconnect SSH.

        Run:
            kubectl run -i --tty load-generator --rm --image=busybox -- /bin/sh

    STEP 4 – Generate Traffic
        while true; do wget -q -O- http://frontend; done            


    STEP 5 – Watch Scaling

        Return first terminal.

        Run:

        kubectl get hpa -w        

        Observe
            Pods increase automatically.        

    STEP 6 – Monitor Pods
        kubectl get pods        

    Multiple frontend pods visible
        STEP 7 – Stop Load
            In BusyBox terminal:
                CTRL + C

                Then:
                exit

        STEP 8 – Verify Scale Down
            kubectl get pods

            Pods reduce gradually.