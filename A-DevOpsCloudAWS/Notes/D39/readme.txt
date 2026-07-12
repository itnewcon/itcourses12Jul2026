Kubernetes Auto Scaling (HPA)

Today we will learn:
    What is Auto Scaling
    What is HPA (Horizontal Pod Autosaler)
    Automatically increase/decrease Pods
    CPU-based Scaling
    Monitor scaling live

Final Goal
    Create deployment
    Enable Metrics Server
    Configure HPA
    Generate load
    Watch pods auto-scale

What is Auto Scaling ?
    Automatically increase pods when traffic increases
    Automatically decrease pods when traffic decreases

    If users increase suddenly: one pod may become slow
    Kubernetes Automatically creates more pods using HPA

What is HPA ?
    HPA = Horizontal Pod Autoscaler

    It scales:
        Pods Horizontally

Why HPA important ?
    Without HPA:
        Application may crash under heavy traffic

    With HPA:
        Better performance
        High availability
        Automatic scaling


Part 2 - Create AWS EC2 Server
    Reuse existing EC2 if already created
    Step 1 - Login AWS
        Search: EC2
        Click: EC2 Dashboard

    Step 2 - Launch Instance
        k8s-server
        amazonlinux2023
        t3.medium
        keypai: devops-key.pem
        ssh 22
        http 80
        custom TCP 30000-32767

        Click launch instance

Part 3 - Connect to EC2 
    Step 3 - Open Terminal
        Use: Git Bash
        VS Code Terminal
        PowerShell
        cd downloads
        chmod 400 devops-key.pem
        ssh -i devops-key.pem ec2-user@public-ip

        Now inside linux server

Part 4 - Verify Minikube
    Step 4 - Check Minikube
        > minikube status
        Running

    Step 5 - Check Nodes
        > kubectl get nodes
          OUTPUT:
            minikube ready



Part 5 - Enable Metrics Server
    HPA needs CPU 
    Metrics Server provides CPU usage..

    Step 6 - Enable Metrics Server
       >  minikube addons enable metrics-server
       
        Output:metrics-server enabled

    Step 7 - Verify Metrics Server
        > kubectl get pods -n kube-system
            OUTPUT: metrics-server Running
        
    
Part 6 - Create Deployment
    Step 8 - Create Deployment
       > kubectl create deployment php-apache --image=k8s.gcr.io/hpa-example

    ? Kubernetes pulled image, created pod, started apache app

    Step 9 - Verify Pods
        > kubectl get pods

        Output: php-apche-**** Running

Part 7 - Expose Application
    Step 10 - Create service
        > kubectl expose deployment php-apache --port=80 --type=NodePort

    Step 11 - Verify Service
        > kubectl get svc

        Outpu:
            php-apache NodePort 80:31245/TCP

        
Port 8 - Create HPA
    Step 12 - Configure Auto Scaling
        > kubectl autoscale deployment php-apache --cpu-percent=50 --min=1 --max=5

    Step 13 - Verify HPA
        kubectl get hpa

        Output:
            php-apache 50% 1  5

    