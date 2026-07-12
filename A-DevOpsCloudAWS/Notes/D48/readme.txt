Ansible Basics
    Inventory Files and playbooks using Ansible

    What is Ansible
    Why use Anible
    Install Ansible
    Create Inventory File
    Create playbooks
    Execute tasks automatically
    Configure remote server access

What is Ansible ?
    Ansible is an automation tool used for:
        Server configuration
        Software installation
        Infrastructure automation
        Deployment automation

    Ansible works agentless
    No software installation needed on target servers

Real Problem:
    Without Ansible:
        Server 1 -> Login
        Server 2 -> Login
        Server 3 -> Login

    With Ansible:
        One Command
            All servers configured automatically


    Learning Objectives:
        Install Ansible
        Configure inventory
        Connect remote servers
        Create playbook
        Run automation tasks

Architecture
    Control Node (Ansible)
            |
        SSH Connection
        |           |
    Node1           Node 2



What you need:
    AWS Account
    Existing EC2 Instance
    SSH Key
    Linux Server 
    Terminal access

Lab Setup - we will create
    EC-1  -  ANsible control node
    EC-2 - managed node


    Learning Objectives:
        Install Ansible
        Configure inventory
        Connect remote servers
        Create playbook
        Run automation tasks

Architecture
    Control Node (Ansible)
            |
        SSH Connection
        |           |
    Node1           Node 2



What you need:
    AWS Account
    Existing EC2 Instance
    SSH Key
    Linux Server 
    Terminal access

Lab Setup - we will create
    EC-1  -  ANsible control node
    EC-2 - managed node

Step 1 – Open AWS Console
    Search:
    EC2 Amazon Linux 2023

    Click:
    Launch Instance

    Add inbound rules:
        Type	Port
        SSH	22

Step 2 - Create Managed Node
    Create second EC2.

    Name:  managed-node

    Same settings.
    Launch.

    Two Servers Ready

Part 2 - Connect to Control Node
    Open Terminal
        GitBash

    Navigate to PEM File
        chmod 400 devops-key.pem

    SSH to Control Node
        ssh -i devops-key.pem ec2-user@IP

    Logged into control node

Part 3 - Install Ansible
    Update Packages
        $ sudo yum update -y

    Install Ansible
        Amazon Linux:
            sudo amazon-linux-extras install ansible2 -y

        if above fails:
            sudo yum install ansible -y

        Verify:
            ansible --version

        Ansible installed


Part 4 - Prepare SSH Access
Ansible communicates using SSH
Copy PEM File to Control Node
    Open New Terminal locally:
        scp -i devops-key.pem devops-key.pem ec2-user@CONTROL-NODE-IP:/home/ec2-user

    Return to SSH Session:
    ls
    devops-key.pem

    Set Permission
    chmod 400 devops-key.pem 

Part 5 - Create Inventory File
    Inventory tells ansible where servers exist

    Create project folder
        mkdir ansible-project
        cd ansible-project

    Create Inventory File
        nano inventory

        Paste:
            #[servers]
            managed-node ansible_host=MANAGED-NODE-IP ansible_user=ec2-user ansible_ssh_private_key_file=/home/ec2-user/devops-key.pem

        replace managed-node ip with actual IP
        Save and exit

Part 6 - Test Connection
    Ping Server
        ansible all -i inventory -m ping

    Expected:
        SUCCESS

    Ansible Connected

Part 7 - Create Playbook
    playbook = Automation instructions

    Create File: nano install-nginx.yml
        ---
            - hosts: all

            become: yes

            tasks:
                - name: Install nginx

                yum:
                    name: nginx
                    state: present

        Save File

    Verify File:
        cat install-nginx.yml

    Run Playbook
        ansible-playbook -i inventory install-nginx.yml

    Nginx installed Automatically


Part 8 - Verify Installation - ec2 second machine
    ssh -i devops-key.pem ec2-user@managed-node-ip

    nginx --version

    Automation successful

    


