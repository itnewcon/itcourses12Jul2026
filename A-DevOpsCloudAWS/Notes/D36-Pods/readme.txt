Pods and Deployment
    What is a Pod
    What is a Deployment
    Create Deployment
    Scale Pods
    Verify running containers

Everything will be done on your existing EC2 server using:
    Minikube
    kubectl
    Docker driver

Part 1 - Theory
    What is a Pod ?
    Pod = Smallest unit in Kubernetes

    A pod contains: One container or multiple containers

    Earlier we used Docker containers directly
    In Kubernetes, contaienrs run inside Pods

What is Deployment ?
    Deployment manages Pods automatically


Deployment Responsibilities
    Create pods
    Restart failed pods
    Scale pods
    Update application versions

    Pod = Employee
    Deployment = Manager

Why not create pods manually.
    Manual Pods:
        If pod crashes -> gone
        No scaling
        no auto recovery

    Deployments solve all this


Pods & Deployments

    We will build:
        ✔ Kubernetes cluster using Minikube
        ✔ Create Deployment
        ✔ Create Pods
        ✔ Scale Pods
        ✔ Access application in browser

    Everything will run on:
        Amazon Web Services EC2 Linux server

    FINAL GOAL
        You will access:
            http://PUBLIC-IP:NODEPORT


and see:

✔ Nginx website running from Kubernetes



PART 1 – CREATE EC2 SERVER
    STEP 1 – Login to AWS Console
        Open browser → Login AWS.

        Search:
            EC2

        Click:
            EC2 Dashboard

    STEP 2 – Launch Instance
        Click:
            Launch Instance


    STEP 3 – Configure Server
        Name: k8s-server

        AMI: Select: Amazon Linux 2023

        Instance Type
            IMPORTANT
            Select:  t2.medium

            Reason:  Kubernetes requires more RAM.

        Key Pair
            Create/select key pair.

            Example: devops-key.pem
            Download file.



    Network Settings
        Click:  Edit
        Add inbound rules:
            | Type       | Port        |
            | SSH        | 22          |
            | HTTP       | 80          |
            | Custom TCP | 30000-32767 |

    Click: Launch Instance



EC2 CREATED

PART 2 – CONNECT TO EC2
    STEP 4 – Open Terminal
        Use:
            ✔ Git Bash
            ✔ VS Code terminal
            ✔ PowerShell

    STEP 5 – Go to PEM Location
        Example:
            cd Downloads

    STEP 6 – Give Permission
        (Only Git Bash)
        chmod 400 devops-key.pem

    STEP 7 – Connect SSH
        Replace PUBLIC-IP.
        ssh -i devops-key.pem ec2-user@PUBLIC-IP

    SUCCESS
        Now you are inside Linux server.

PART 3 – INSTALL DOCKER
    STEP 8 – Update Linux
        sudo yum update -y

    STEP 9 – Install Docker
        sudo yum install docker -y

    STEP 10 – Start Docker
        sudo systemctl start docker
        sudo systemctl enable docker

    STEP 11 – Give Docker Permission
        sudo usermod -aG docker ec2-user

    STEP 12 – Logout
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

    STEP 17 – Verify kubectl
        kubectl version --client
        kubectl Installed



PART 5 – INSTALL MINIKUBE

    STEP 18 – Download Minikube
        > curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64

    STEP 19 – Install Minikube
        > sudo install minikube-linux-amd64 /usr/local/bin/minikube

    STEP 20 – Verify Minikube
        > minikube version

        Minikube Installed



PART 6 – START KUBERNETES CLUSTER
    STEP 21 – Start Cluster
    VERY IMPORTANT
        minikube start --driver=docker

    Wait 3–5 minutes.
    SUCCESS MESSAGE

    Done! kubectl is now configured




PART 7 – VERIFY CLUSTER
    STEP 22 – Check Node
        > kubectl get nodes

    Output
        minikube Ready



PART 8 – CREATE DEPLOYMENT
    STEP 23 – Create Deployment
        kubectl create deployment my-nginx --image=nginx

        What Happened?
            Kubernetes:
                ✔ Pulled nginx image
                ✔ Created pod
                ✔ Started container

    STEP 24 – Verify Deployment
        kubectl get deployments

        Output
            my-nginx   1/1




STEP 25 – Check Pods
    kubectl get pods
    Output
        my-nginx-xxxxx   Running




PART 9 – EXPOSE APPLICATION
    STEP 26 – Create Service
        > kubectl expose deployment my-nginx --type=NodePort --port=80

    STEP 27 – Verify Service
        > kubectl get svc
            
        Example Output
            my-nginx   NodePort   80:31245/TCP




IMPORTANT

    Your NodePort may differ.
        Example:
            31245




PART 10 – OPEN SECURITY GROUP PORT
    STEP 28 – Open NodePort
        Go to AWS Console:
            EC2 → Security Groups

        Add inbound rule:
            | Type       | Port  |
            | Custom TCP | 31245 |

        Click:Save

    PART 11 – OPEN WEBSITE
        STEP 29 – Open Browser
            http://PUBLIC-IP:31245
            
            RESULT
                ✔ Nginx webpage visible
                ✔ Kubernetes deployment working

    PART 12 – SCALE PODS
        STEP 30 – Scale Deployment
            kubectl scale deployment my-nginx --replicas=3

        STEP 31 – Verify Pods
            kubectl get pods

            # Output
                my-nginx-abcde   Running
                my-nginx-fghij   Running
                my-nginx-klmno   Running

            # Kubernetes automatically created 3 pods



PART 13 – TEST SELF-HEALING
    STEP 32 – Delete One Pod
        Copy one pod name.
        Example:
            kubectl delete pod my-nginx-abcde

    STEP 33 – Check Again
        kubectl get pods

    RESULT
        New pod automatically created.


    This is self-healing.
    If application crashes, Kubernetes recreates it automatically.



IMPORTANT COMMANDS

    ## Get deployments
    kubectl get deployments

    ## Get pods
    kubectl get pods

    ## Get services
    kubectl get svc

    ## Scale deployment
    kubectl scale deployment my-nginx --replicas=5

    ## Delete deployment
    kubectl delete deployment my-nginx


COMMON BEGINNER ERRORS
    minikube start fails
        Use: t2.medium

    Website not opening
        Open NodePort in Security Group

    Docker permission issue
        Reconnect SSH after:
            sudo usermod -aG docker ec2-user


FINAL SUMMARY
    ✔ Installed Kubernetes on AWS
    ✔ Created deployment
    ✔ Exposed service
    ✔ Scaled pods
    ✔ Learned self-healing

INTERVIEW TIP
    What is Deployment?
    ✔ Object that manages pods

    What is scaling?
    ✔ Increasing/decreasing pod replicas





