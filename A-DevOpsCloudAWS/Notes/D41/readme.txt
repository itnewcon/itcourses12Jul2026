Terraform Basics
    Create AWS EC2 instance using Terraform

What is Terraform ?
    Terraform is an Infrastructure as Code (IaC) tool developed by HashiCorp.    

Instead of manually creating cloud resources from AWS console, we write code and 
terraform creates them automatically.

Traditional Method
    Login AWS
        Open EC2
            Launch Instance
                Configure Security Group
                    Create Server


Terramform Method
    Write Terraform Code
        Terraform Apply
            EC2 Created automatically

Learning Objectives 
    By the end of this session, you will:
        Install Terraform
        Configure AWS CLI
        Create Terraform Project
        Launch EC2 using Terraform
        Destroy Infrastructure using Terraform            

Architecture
    Terraform
        ↓
    AWS API
        ↓
    EC2 Instance


Before starting, ensure you have:
    AWS Account
    You should already have:
        AWS Account
        IAM User
        Access key
        Sectret key

    Local Machine
        You need:
            Windows 10/11
            VSCode

Part 1 - Install Terraform
    Download Terraform
        Terraform Downloads
        Download: Windows AMD64

    Unzip: terraform.exe

    Create Folder:  C:\Terraform 
             Move:         terraform.exe
    
    Search: Add to Path
        Search: Environment Variables
        Edit System Env Variables
        Click: Env Variables
        Path: C:\Terraform


    Verify Installation:
        CMD:
            > terraform -version

        Terraform Installed


PART 2 – INSTALL AWS CLI
    Download AWS CLI
        Download from:
            AWS CLI Installer
            Install using default settings.

    Verify AWS CLI

        Open CMD:
            > aws --version

        Example:
            aws-cli/2.x.x
            AWS CLI Installed

Part 3 - Create AWS access keys
    Login AWS
        AWS Console
        Search: IAM
    
    Create Access Key
        Go:
            IAM -> Users -> Your User -> Security Credentials -> Create Access Key
        Save:
            Access Key ID
            Secret Access Key
            Store Securely

Part 4 - Configure AWS CLI
    CMD > aws configure
    Enter:  AWS Access Key ID
            AWS Secret Access Key
            Region
            Output format
    Example:
        ap-south-1
        json    

    Verify AWS Access
        aws sts get-caller-identity

        [ you should see your AWS account details ]

    AWS CLI Connected        


Part 5 - Create  Terraform Project
    Create project folder : Terraform-EC2
    Open in VSCode
    Create file: main.tf
        provider "aws" {
            region = "ap-south-1"
        }

    resource "aws_instance" "myserver" {
        ami = "ami-0f58b397bc5c1f2e8"
        instance_type = "t3.micro"
        tags = {
            Name = "Terraform-Server"
        }
    }

Part 6 - Intialize Terraform
    Open Terminal
        cd Terraform-EC2

    Initialize: terraform init
        Note: Downloads AWS provider, Creates plugin files

Part 7 - Validate Code
    > terraform validate    
    Success


Part 8 - Preview Changes
    Run : terraform plan

    Note 1 resource added 

Part 9 - Create EC2
    Apply: terraform apply
    asks: Enter a value: yes

    Terraform creates EC2 instance automatically

 Part 10 - Verify EC2
    Go AWS Console:
        EC2 → Instances

    You should see:
        Terraform-Server            


Part 11 - View Terraform State
    Show Resources: cmd> terraform show
    displays full ec2 details

    Notice: terraform.tfstate
    created automatically

Part 12 - Destroy REsources
    terraform destroy

    do you want to destroy ? yes
    EC2 deleted

FINAL TERRAFORM WORKFLOW
    Create main.tf [ permission administrator access ]
        ↓
    terraform init
        ↓
    terraform validate
        ↓
    terraform plan
        ↓
    terraform apply
        ↓
    EC2 Created
        ↓
    terraform destroy
        ↓
    EC2 Deleted            

Interview Questions
    What is Terraform?

    Infrastructure as Code tool used to automate cloud infrastructure.

    What is terraform init?

    Downloads required providers and initializes project.

    What is terraform plan?

    Shows changes before creation.

    What is terraform apply?

    Creates actual infrastructure.

    What is terraform destroy?

    Deletes infrastructure created by Terraform.

    What is terraform.tfstate?

    State file that tracks resources managed by Terraform.







