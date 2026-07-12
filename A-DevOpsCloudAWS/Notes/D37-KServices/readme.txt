Kubernetes Services

What is a Service in Kubernetes
What is NodePort
What is LoadBalancer
Expose application to browser
Access app publicly

Everything will run on: AWS EC2 using Kubernetes + Minikube

Learning Objectives 
    Understand Kubernetes Services
    Create NodePort service
    Access application in browser
    Understand LoadBalancer concept

What is a Kubernetes Service?
    Service = Permanent network access to Pods        

    Pods are temporary.
        If pod restarts: IP Changes

    So users can not directly access pods

    Services provide stable access.


Why Services Needed?
    Without service:
        Pod IP changes
        No stable URL
        Difficult communication

    With service:
        Stable access
        Load balancing
        External access

Types of Services
    Type	        Purpose
    ClusterIP	    Internal communication
    NodePort	    Public access using port
    LoadBalancer	Cloud load balancer                     

What is NodePort?

    NodePort exposes application using:
    EC2-IP:PORT

    Example:
    http://13.232.x.x:31245

What is LoadBalancer?
    Cloud provider creates external load balancer.

    In real AWS EKS:
    AWS creates ELB automatically

    In Minikube:
        LoadBalancer mostly works as simulation only


HANDS-ON

# 🧑‍🏫 Day 37 – Kubernetes Services (Hands-On From Scratch)

We will do everything step-by-step on:

👉 Amazon Web Services EC2
using
👉 Kubernetes + Minikube

---

# 🎯 FINAL GOAL

You will:

✔ Create Kubernetes deployment
✔ Create NodePort service
✔ Access website in browser
✔ Create LoadBalancer service

---

# 🟢 PART 1 – CREATE AWS EC2 SERVER

---

# 🔥 STEP 1 – Login to AWS

Open browser.

Login AWS Console.

Search:

```text id="jlwm5p"
EC2
```

Click:

👉 EC2 Dashboard

---

# 🔥 STEP 2 – Launch Instance

Click:

👉 Launch Instance

---

# 🔥 STEP 3 – Configure Instance

---

## 👉 Name

```text id="jlwm6q"
k8s-server
```

---

## 👉 AMI

Choose:

✔ Amazon Linux 2023

---

## 👉 Instance Type

⚠ IMPORTANT

Choose:

```text id="jlwm7r"
t2.medium
```

Kubernetes needs more RAM.

---

## 👉 Key Pair

Create/select:

```text id="jlwm8s"
devops-key.pem
```

Download it.

---

## 👉 Network Settings

Click:

👉 Edit

Add inbound rules:

| Type       | Port        |
| ---------- | ----------- |
| SSH        | 22          |
| HTTP       | 80          |
| Custom TCP | 30000-32767 |

---

Click:

👉 Launch Instance

---

# 🎉 EC2 CREATED

---

# 🟢 PART 2 – CONNECT TO EC2

---

# 🔥 STEP 4 – Open Terminal

Use:

✔ Git Bash
✔ VS Code Terminal
✔ PowerShell

---

# 🔥 STEP 5 – Go to PEM Location

Example:

```bash id="jlwm9t"
cd Downloads
```

---

# 🔥 STEP 6 – Give Permission

(Git Bash only)

```bash id="jlwm0u"
chmod 400 devops-key.pem
```

---

# 🔥 STEP 7 – Connect SSH

Replace PUBLIC-IP.

```bash id="jlwm1v"
ssh -i devops-key.pem ec2-user@PUBLIC-IP
```

---

# 🎉 SUCCESS

Now you are inside Linux server.

---

# 🟢 PART 3 – INSTALL DOCKER

---

# 🔥 STEP 8 – Update Linux

---

```bash id="jlwm2w"
sudo yum update -y
```

---

# 🔥 STEP 9 – Install Docker

---

```bash id="jlwm3x"
sudo yum install docker -y
```

---

# 🔥 STEP 10 – Start Docker

---

```bash id="jlwm4y"
sudo systemctl start docker
sudo systemctl enable docker
```

---

# 🔥 STEP 11 – Give Docker Permission

---

```bash id="jlwm5z"
sudo usermod -aG docker ec2-user
```

---

# 🔥 STEP 12 – Logout

---

```bash id="jlwm6a"
exit
```

Reconnect SSH again.

---

# 🔥 STEP 13 – Verify Docker

---

```bash id="jlwm7b"
docker --version
```

---

# 🎉 Docker Installed

---

# 🟢 PART 4 – INSTALL kubectl

---

# 🔥 STEP 14 – Download kubectl

---

```bash id="jlwm8c"
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
```

---

# 🔥 STEP 15 – Make Executable

---

```bash id="jlwm9d"
chmod +x kubectl
```

---

# 🔥 STEP 16 – Move to PATH

---

```bash id="jlwm0e"
sudo mv kubectl /usr/local/bin/
```

---

# 🔥 STEP 17 – Verify kubectl

---

```bash id="jlwm1f"
kubectl version --client
```

---

# 🎉 kubectl Installed

---

# 🟢 PART 5 – INSTALL MINIKUBE

---

# 🔥 STEP 18 – Download Minikube

---

```bash id="jlwm2g"
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
```

---

# 🔥 STEP 19 – Install Minikube

---

```bash id="jlwm3h"
sudo install minikube-linux-amd64 /usr/local/bin/minikube
```

---

# 🔥 STEP 20 – Verify Minikube

---

```bash id="jlwm4i"
minikube version
```

---

# 🎉 Minikube Installed

---

# 🟢 PART 6 – START KUBERNETES CLUSTER

---

# 🔥 STEP 21 – Start Minikube

---

⚠ VERY IMPORTANT

```bash id="jlwm5j"
minikube start --driver=docker
```

---

⏳ Wait 3–5 minutes.

---

# 🎉 SUCCESS MESSAGE

```text id="jlwm6k"
Done! kubectl is now configured
```

---

# 🟢 PART 7 – VERIFY CLUSTER

---

# 🔥 STEP 22 – Check Nodes

---

```bash id="jlwm7l"
kubectl get nodes
```

---

# 🎉 Output

```text id="jlwm8m"
minikube   Ready
```

---

# 🟢 PART 8 – CREATE DEPLOYMENT

---

# 🔥 STEP 23 – Create Nginx Deployment

---

```bash id="jlwm9n"
kubectl create deployment my-nginx --image=nginx
```

---

# 🧠 What Happened?

Kubernetes:

✔ Downloaded nginx image
✔ Created pod
✔ Started container

---

# 🔥 STEP 24 – Verify Deployment

---

```bash id="jlwm0o"
kubectl get deployments
```

---

# 🎉 Output

```text id="jlwm1p"
my-nginx   1/1
```

---

# 🔥 STEP 25 – Verify Pods

---

```bash id="jlwm2q"
kubectl get pods
```

---

# 🎉 Output

```text id="jlwm3r"
my-nginx-xxxxx   Running
```

---

# 🟢 PART 9 – CREATE NODEPORT SERVICE

---

# 🔥 STEP 26 – Create Service

---

```bash id="jlwm4s"
kubectl expose deployment my-nginx --type=NodePort --port=80
```

---

# 🧠 What Happened?

Kubernetes created service.

---

# 🔥 STEP 27 – Verify Services

---

```bash id="jlwm5t"
kubectl get svc
```

---

# 🎉 Example Output

```text id="jlwm6u"
my-nginx   NodePort   80:31245/TCP
```

---

⚠ IMPORTANT

Your NodePort will be different.

Example:

```text id="jlwm7v"
31245
```

---

# 🟢 PART 10 – OPEN SECURITY GROUP PORT

---

# 🔥 STEP 28 – Open AWS Security Group

---

Go to:

EC2 → Instances

Select instance.

---

Scroll down:

👉 Security

Click:

👉 Security Group

---

Click:

👉 Edit inbound rules

---

Add:

| Type       | Port  |
| ---------- | ----- |
| Custom TCP | 31245 |
| Custom TCP | 8080  |  Try this one

⚠ Use YOUR NodePort.

---

Click:

👉 Save Rules

---

# 🟢 PART 11 – ACCESS APPLICATION

---

# 🔥 STEP 29 – Copy Public IP

---

EC2 Dashboard → Copy Public IPv4

Example:

```text id="jlwm8w"
13.233.xx.xx
```

---

# 🔥 STEP 30 – Open Browser

---

```text id="jlwm9x"
http://PUBLIC-IP:31245
```

---

# 🎉 RESULT

✔ Nginx webpage visible

---

# 🧠 HOW TRAFFIC FLOWS

---

```text id="jlwm0y"
Browser
   ↓
EC2 Public IP
   ↓
NodePort Service
   ↓
Pod
```

---

# 🟢 PART 12 – SCALE PODS

---

# 🔥 STEP 31 – Scale Deployment

---

```bash id="jlwm1z"
kubectl scale deployment my-nginx --replicas=3
```

---

# 🔥 STEP 32 – Verify Pods

---

```bash id="jlwm2a"
kubectl get pods
```

---

# 🎉 Output

```text id="jlwm3b"
3 Running Pods
```

---

# 🧠 Kubernetes automatically distributes traffic

---

# 🟢 PART 13 – CREATE LOADBALANCER SERVICE

---

# 🔥 STEP 33 – Create Deployment

---

```bash id="jlwm4c"
kubectl create deployment my-nginx-lb --image=nginx
```

---

# 🔥 STEP 34 – Create LoadBalancer Service

---

```bash id="jlwm5d"
kubectl expose deployment my-nginx-lb --type=LoadBalancer --port=80
```

---

# 🔥 STEP 35 – Verify Services

---

```bash id="jlwm6e"
kubectl get svc
```

---

# 🎉 Output

```text id="jlwm7f"
my-nginx-lb   LoadBalancer
```

---

# 🧠 IMPORTANT BEGINNER UNDERSTANDING

In Minikube:

⚠ External IP may stay pending

This is normal.

Because:

✔ Minikube is local Kubernetes
✔ Not full AWS EKS

---

# 🟢 PART 14 – CLEANUP

---

# 🔥 STEP 36 – Delete Services

---

```bash id="jlwm8g"
kubectl delete svc my-nginx
```

---

```bash id="jlwm9h"
kubectl delete svc my-nginx-lb
```

---

# 🔥 STEP 37 – Delete Deployments

---

```bash id="jlwm0i"
kubectl delete deployment my-nginx
```

---

```bash id="jlwm1j"
kubectl delete deployment my-nginx-lb
```

---

# ⚠ COMMON BEGINNER ERRORS

---

## ❌ Website not opening

Check:

✔ Correct NodePort
✔ Security Group open
✔ Pod running

---

## ❌ Pods not starting

Check:

```bash id="jlwm2k"
kubectl get pods
```

---

## ❌ Docker permission issue

Reconnect SSH after:

```bash id="jlwm3l"
sudo usermod -aG docker ec2-user
```

---

# 🏁 FINAL SUMMARY

---

✔ Installed Kubernetes on AWS
✔ Created deployment
✔ Created NodePort service
✔ Accessed application publicly
✔ Scaled pods
✔ Created LoadBalancer service

---

# 🎯 INTERVIEW TIP

---

👉 “What is Service in Kubernetes?”

✔ Stable network access for pods

---

👉 “What is NodePort?”

✔ Exposes app using server port

---

👉 “What is LoadBalancer?”

✔ Cloud-managed external load balancer

---

# 🚀 NEXT STEP

If you want, I can guide:

✅ Day 38 – Kubernetes YAML Files
✅ Deploy apps using YAML
✅ ReplicaSets
✅ Rolling Updates
✅ Real Kubernetes project

Just tell me 👍


kubectl port-forward service/my-nginx 8080:80 --address 0.0.0.0

http://18.60.117.60:8080/