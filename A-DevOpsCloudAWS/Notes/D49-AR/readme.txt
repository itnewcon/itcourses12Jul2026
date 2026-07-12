Ansible Roles
App Deployment Automation using Ansible Roles
Today we will learn:
    ✔ What are Ansible Roles
    ✔ Why Roles are used
    ✔ Create Role Structure
    ✔ Automate Nginx Installation
    ✔ Deploy a Website Automatically
    ✔ Execute Role-Based Playbooks


What Problem Do Roles Solve ?
    Imagine you have a playbook with 500 lines:
        Install Nginx
        Create Directory
        Copy Website Files
        Start Service
        Configure Firewall

    Everything is inside one file

    After some time:
        Difficult to maintain
        Difficult to reuse
        Difficult for teams

    Solution = Roles
    Roles Organize playbooks into folders.

    roles
        nginx
            tasks
            files
            templates
            handlers

        apache

    much easier to manage


Company has : 100 servers
    Need to install:
        Nginx
        Deploy website
        Start Service

    Instead of manually logging into server, one Ansible Role can do everything


Create Ansible Role
Create Tasks
Deploy Application
Run Role
Verify Deployment

Architecture
    Ansible Control Node
            |
        Ansible Role
            |
      Managed Node
            |
    Website Automatically Deployed


You should already have:
    EC2 Control Node
    Managed Node
    Ansible Installed
    Inventory Working
    SSH Connectivity Working

    Verify: ansible all -i inventory -m ping

    Expected: Success


Project
    We will automate:
        Install Nginx
        Create Website
        Deploy html Page
        Start Service

Part 1 - Connect to Control Node
    SSH into Control Node:
        ssh -i devo.pem ec2-user@IP


Part 2 - Create Project

    Create Folder
        > mkdir ansible-role-project
        > cd ansible-role-project

    Create Inventory
        > nano inventory
          Type: managed-node ansible_host=MANAGED-NODE-IP ansible_user=ec2-user ansible_ssh_private_key_file=/home/ec2-user/devops-key.pem 


        Replace this : MANAGED-NODE-IP with actual Public IP

        Save

Part 3 - Create Role
    Generate Role Structure
        Run: ansible-galaxy init nginx-role    

    Expected:
        nginx-role/
        ├── defaults
        ├── files
        ├── handlers
        ├── meta
        ├── tasks
        ├── templates
        ├── tests
        └── vars

    Role Created.


Part 4 - Create Tasks
    Open Tasks File
        nano nginx-role/tasks/main.yml

    Delete existing content.

    Paste:
        ---
        - name: Install Nginx
        yum:

            name: nginx

            state: present

        - name: Start Nginx

        service:

            name: nginx

            state: started

            enabled: yes



    Save.


    What Happens?
        Task 1:
            Install Nginx

        Task 2:
            Start Nginx

Part 5 - Create Website
    Create HTML File

    > nano nginx-role/files/index.html
     Type:
        <html>
            <head>
                <title>DevOps Project</title>
            </head>

            <body>
                <h1>Website Deployed Using Ansible Role</h1>
                <h2>Day 49 Practical</h2>
            </body>

        </html>


    Save Ctrl + o   
    Ctrl + x 


PART 6 – COPY WEBSITE AUTOMATICALLY

    Update Task File
        Open:
        > nano nginx-role/tasks/main.yml
            - name: Copy Website
              copy:
                    src: index.html
                    dest: /usr/share/nginx/html/index.html


        Final File:

            - name: Install Nginx
            yum:
                name: nginx
                state: present

            - name: Start Nginx
            service:
                name: nginx
                state: started
                enabled: yes

            - name: Copy Website
            copy:
                src: index.html
                dest: /usr/share/nginx/html/index.html

PART 7 - Create Playbook
    Create Main Playbook
        nano site.yml

    - hosts: webservers
      become: yes
      roles:
            - nginx-role


    Save


    roles:
        -nginx-role ? Run all tasks inside role

Part 8 - Test Connectivity
    Verify Inventory
        > ansible all -i inventory -m ping    

    Success

Part 9 - Run Role

    Execute Playbook
        > ansible-playbook -i inventory site.yml

    Expected:
        Play Recap
        ok=3
        changed=3
        failed=0

        Deployment Completed

Part 10 - Verify Deployment
    SSH into Managed Node
        ssh -i key @

    Verify Nginx
        sudo systemctl status nginx

        Expected:
            active(Running)

    Verify Website File
        cat /usr/share/nginx/html/index.html

        your html file 


    Configure Security Group
        AWS Console
        EC2 → Managed Node

        Security Group
        Inbound Rules
        Add:
            Type	Port
            HTTP	80        
    save

    Open Browser
        http://IP

    Website Live


Role Structure:
    nginx-role
    │
    ├── tasks
    │     └── main.yml
    │
    ├── files
    │     └── index.html
    │
    ├── handlers
    │
    ├── templates
    │
    ├── vars
    │
    └── defaults


INTERVIEW QUESTIONS
    What is an Ansible Role?
        A reusable collection of tasks, files, templates, and variables.

    Why use Roles?
        To organize and reuse automation code.

    What command creates a role?
        ansible-galaxy init role-name

    What is tasks/main.yml?
        Main task file executed by the role.

    Difference between Playbook and Role?
        Playbook = Overall automation workflow.
        Role = Modular reusable component.    


Summary
Today you learned:

    Ansible Roles
    Role Directory Structure
    Nginx Installation Automation
    Website Deployment Automation
    Role-Based Playbooks        