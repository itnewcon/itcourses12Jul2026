Install Jenkins on EC2

EC2 instance (Amazon Linux)
Port 8080 open in Security Groups

Add Rule:
    Custom TCP : 8080


    STEP 0 – PREREQUISITES

    ✔ EC2 instance (Amazon Linux 2 or Amazon Linux 2023)
    ✔ Security Group configured

    Add Inbound Rule:
    Type	Port
    Custom TCP	8080

    Also ensure:

    Port 22 (SSH) is open
    Internet access is available (important for repo download)

Step 1- Connect to EC2 
    ssh -i my-key.pem ec2-user@public-ip


Step 2 - Install Java
    sudo yum install java-17-amazon-corretto -y

    java --version


Note: FIX REPO ISSUE : sudo rm -f /etc/yum.repos.d/jenkins.repo

Step 3 - Install Jenkins
    sudo wget -O /etc/yum.repos.d/jenkins.repo https://pkg.jenkins.io/redhat-stable/jenkins.repo

    sudo rpm --import https://pkg.jenkins.io/redhat-stable/jenkins.io-2023.key

    sudo yum install jenkins -y

Step 4 - Start Jenkins
    sudo systemctl start jenkins
    sudo systemctl enable jenkins
    sudo systemctl status jenkins

Step 5 - Open jenkins in browser
    http://public-ip:8080

Step 6 - Unlock Jenkins
    sudo cat /var/lib/jenkins/secrets/initialAdminPassword

    Copy paste in browser

Step 7 - Install Plugins

Click:

✔ Install Suggested Plugins

JENKINS READY