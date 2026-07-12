Final DevOps Project

Git->Jenkins->Docker->Kubernetes->AWS infrastructure via Terraform

Project Objective

    Build a complete DevOps pipeline where:

    Developer
        ↓
    Git Push
        ↓
    GitHub
        ↓
    Jenkins
        ↓
    Build Application
        ↓
    Docker Image
        ↓
    Docker Hub
        ↓
    Kubernetes Deployment
        ↓
    AWS Infrastructure

    Everything automated.



Developer
    │
    ▼
GitHub Repository
    │
    ▼
Jenkins Server
    │
    ├── Maven Build
    ├── Unit Test
    ├── Docker Build
    └── Docker Push
    │
    ▼
Docker Hub
    │
    ▼
Kubernetes Cluster
    │
    ▼
Application Pods
    │
    ▼
Load Balancer
    │
    ▼
Users    


Project Modules
Phase	Technology
Phase 1	Terraform
Phase 2	AWS Infrastructure
Phase 3	Ansible
Phase 4	Git
Phase 5	Jenkins
Phase 6	Docker
Phase 7	Kubernetes
Phase 8	Monitoring


PHASE 1 – INFRASTRUCTURE AS CODE
    Terraform
    Objective
        Create AWS infrastructure automatically.

    Resources to Create
        VPC
        Public Subnet
        Internet Gateway
        Route Table
        EC2 Jenkins Server
        EC2 Kubernetes Server
        Security Groups


    Terraform Folder Structure
        terraform
        │
        ├── main.tf
        ├── variables.tf
        ├── outputs.tf
        └── terraform.tfvars
    Deploy Infrastructure
        terraform init
        terraform plan
        terraform apply

    AWS Infrastructure Created


PHASE 2 – CONFIGURATION MANAGEMENT
    Ansible
    Objective
        Configure all servers automatically.

    Ansible Tasks

    Install:
        Java
        Git
        Docker
        Jenkins
        kubectl
        Minikube

    Inventory Example
        [jenkins]

        jenkins-server

        [kubernetes]

        k8s-server

    Playbook Example
        Install Java

        Install Docker

        Install Jenkins

        Start Services
    
    Execute
        ansible-playbook setup.yml
    Servers Configured



PHASE 3 – APPLICATION DEVELOPMENT
    Sample Java Application

    Use:
        Spring Boot

    or

    Java Maven Project
    Application Structure
        application
        │
        ├── src
        ├── pom.xml
        └── Dockerfile
    Test Locally
        mvn clean package

    Expected:
        target/app.jar

    Application Ready


PHASE 4 – GIT VERSION CONTROL
    Initialize Repository
        git init

    Commit Code
        git add .
        git commit -m "Initial Commit"

    Push GitHub
        git push origin main
        
    Source Code Available



PHASE 5 – JENKINS CI PIPELINE
    Create Jenkins Job

    Type:
        Pipeline
    
    Connect GitHub
        Repository URL:
        https://github.com/yourrepo
    
    Jenkins Stages
        Checkout
        Build
        Test
        Docker Build
        Docker Push
        Deploy

    Jenkinsfile
        pipeline {

        agent any

        stages {

        stage('Checkout') {

            steps {

                git 'repo-url'

            }

        }

        stage('Build') {

            steps {

                sh 'mvn clean package'

            }

        }

        }
        }
    CI Pipeline Created


PHASE 6 – DOCKERIZATION
    Dockerfile
        FROM openjdk:17

        COPY target/app.jar app.jar

        ENTRYPOINT ["java","-jar","app.jar"]
    
    Build Image
        docker build -t devops-app .
    
    Test Container
        docker run -p 8080:8080 devops-app
    
    Container Ready

PHASE 7 – PUSH TO DOCKER HUB
    Login
        docker login
    Tag
        docker tag devops-app username/devops-app:v1
    Push
        docker push username/devops-app:v1
    
    Image Published

PHASE 8 – KUBERNETES DEPLOYMENT
    deployment.yaml
        apiVersion: apps/v1
        kind: Deployment
        metadata:
        name: devops-app
    
    Apply
        kubectl apply -f deployment.yaml
    
    Verify
        kubectl get pods

    Expected:

    Running
        Application Running


PHASE 9 – SERVICE EXPOSURE
    service.yaml
        apiVersion: v1
        kind: Service
        metadata:
            name: devops-service
    Apply
        kubectl apply -f service.yaml
    Verify
        kubectl get svc
    Application Accessible        


COMPLETE PROJECT FLOW
Developer
   │
   ▼
Git
   │
   ▼
GitHub
   │
   ▼
Jenkins
   │
   ▼
Maven Build
   │
   ▼
Docker Image
   │
   ▼
Docker Hub
   │
   ▼
Kubernetes
   │
   ▼
Application Running
   │
   ▼
Prometheus
   │
   ▼
Grafana Dashboard




PROJECT DELIVERABLES

Should Submit:
    Source Code
        GitHub Repository

    Terraform Code
        main.tf
        variables.tf
        outputs.tf

    Ansible Code
        inventory
        playbooks
        roles

    Jenkinsfile
        CI/CD Pipeline

    Dockerfile
        Container Build

    Kubernetes Files
        deployment.yaml
        service.yaml

    Monitoring Screenshots
        Prometheus
        Grafana

Interview Questions
    What is Infrastructure as Code?
    Managing infrastructure using code tools like Terraform.

    Why use Ansible with Terraform?
    Terraform creates infrastructure.
    Ansible configures infrastructure.

    What is CI/CD?
    Continuous Integration and Continuous Deployment.

    Why Docker?
    Provides consistent application environments.

    Why Kubernetes?
    Container orchestration and scaling.

    Why Prometheus?
    Metrics collection and monitoring.

    Why Grafana?
    Visualization of monitoring data.




