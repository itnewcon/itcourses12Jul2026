What is ConfigMap
What is Secret
Why configurations are separated from application
Store environment variables securely
Use ConfigMap & Secret inside Pods

Everything will run on: AWS EC2 using Kubernetes + Minkube

Learning Objectives:
    Understand ConfigMaps
    Understand Secrets
    Create ConfigMaps
    Create Secrets
    Inject configuration into Pods

What is ConfigMap?
    ConfigMap stores:    
        Configuration data
        Environment variables
        Application settings

    Instead of hardcoding values inside application:
        DB name
        Environment
        API URL
    We store them separately using ConfigMap            


What is Secret?
    Secret stores:
        Passwords, API Kyes, Tokens, Sensite data
    
    Passwords should never be hardcoded
    Secrets help securely manage sensitive information

Difference Between ConfigMap & Secret
    ConfigMap	        Secret
    Normal config	    Sensitive data
    Plain text	        Base64 encoded


Connect to EC2
    ssh -i devops-key.pem ec2-user@PUBLIC-IP

Verify Minikube
    minikube --version

CREATE CONFIGMAP
    Create ConfigMap
    Run:
        kubectl create configmap app-config --from-literal=ENV=production

    What Happened?
            
        Kubernetes created ConfigMap named:
            app-config

        with:
            ENV=production

    STEP 4 – Verify ConfigMap
        kubectl get configmap

    STEP 5 – Describe ConfigMap
        kubectl describe configmap app-config
        
        oTPUT
        ENV=production

PART 4 – CREATE SECRET
    STEP 6 – Create Secret
        kubectl create secret generic db-secret --from-literal=PASSWORD=admin123        

    What Happened?
        Kubernetes created Secret:
            db-secret

    STEP 7 – Verify Secret
        kubectl get secrets

    STEP 8 – Describe Secret
        kubectl describe secret db-secret

PART 5 – CREATE POD USING CONFIGMAP & SECRET
    STEP 9 – Create YAML File
        Create file:
            nano pod.yaml        

        STEP 10 – Paste YAML
            apiVersion: v1
            kind: Pod

            metadata:
            name: config-demo

            spec:
            containers:
            - name: nginx-container
                image: nginx

                env:
                - name: ENVIRONMENT
                valueFrom:
                    configMapKeyRef:
                    name: app-config
                    key: ENV

                - name: DB_PASSWORD
                valueFrom:
                    secretKeyRef:
                    name: db-secret
                    key: PASSWORD

STEP 11 – Save File

    Press:

    CTRL + X
    Y
    Enter

CREATE POD
    STEP 12 – Apply YAML
        kubectl apply -f pod.yaml

        Output
        pod/config-demo created

    Verify Pod
        kubectl get pods

        config-demo   Running


VERIFY ENV VARIABLES
    STEP 14 – Open Pod Shell
        kubectl exec -it config-demo -- /bin/bash    

    Check Environment Variable
        echo $ENVIRONMENT

    Check Secret
        echo $DB_PASSWORD

