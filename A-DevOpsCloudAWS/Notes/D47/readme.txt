Terraform Advanced
Create AWS VPC using Terraform + Understand State Management

Today we will learn,
    What is VPC
    What is Terraform State
    Create Custom VPC
    Create Public Subnet
    Create Internet Gateway
    Create Route Table
    Associate Route Table
    Understand terraform.tfstate

What is VPC ?
    VPC = Virtual Private Cloud
    Think of VPC as your own private Network inside AWS

    AWS Cloud
        Your VPC
            Public Subnet
            Private Subnet
            EC2 Instances
        
        Other Customer VPCs

    Every company typically creates its own VPC

Learning Objectives
    Create VPC using Terraform
    Create Public Subnet
    Create Internet Gateway
    Configure Route Table
    Understand Terraform State
    Verify resources in AWS

Architecture
    Internet
        │
        ▼
    Internet Gateway
        │
        ▼
    Route Table
        │
        ▼
    Public Subnet
        │
        ▼
       VPC


AWS Account -> AWS CLI Installed -> Terraform Installed

Verify:
    > aws sts get-caller-identity

    {
        "Account":"****"
    }


Step 1 - Create Folder

Step 2 - Open VSCode
         Open Project folder
Step 3 - Create File
    main.tf
        provider "aws" {
            region = "ap-south-1"
        }

        resource "aws_vpc" "myvpc" {

            cidr_block = "10.0.0.0/16"

            tags = {
                Name = "Terraform-VPC"
            }
        }



        resource "aws_subnet" "public_subnet" {
            vpc_id = aws_vpc.myvpc.id
            cidr_block = "10.0.1.0/24"
            availability_zone = "ap-south-1a"

            tags = {
                Name = "Public-Subnet"
            }
        }


        resource "aws_internet_gateway" "igw" {

            vpc_id = aws_vpc.myvpc.id

            tags = {
                Name = "Terraform-IGW"
            }
        }



    resource "aws_route_table" "public_rt" {

        vpc_id = aws_vpc.myvpc.id

        route {

            cidr_block = "0.0.0.0/0"

            gateway_id = aws_internet_gateway.igw.id
        }

        tags = {
            Name = "Public-RouteTable"
        }
    }

    resource "aws_route_table_association" "public_assoc" {
        subnet_id = aws_subnet.public_subnet.id
        route_table_id = aws_route_table.public_rt.id
    }



        Setting	Meaning
        10.0.0.0/16	VPC Network
        Name	VPC Name



        Subnet belongs to VPC.
            VPC
            └── Public Subnet

        cidr_block = "0.0.0.0/0"   ?? all internet traffic

        VPC
        │
        ├── Public Subnet
        │
        └── Route Table
            │
            └── Internet Gateway



Open Terminal
    initialize : terraform init
    validate: terraform validate
    plan: terraform plan
    apply: terraform apply
            yes


Verify in AWS
    AWS Console
        Search: VPC
        Open: Your VPCs
        You should see: Terraform-VPC

    Verify Subnet         
        Open Subnets
            expected: Public-Subnet

    
    Verify Internet Gateway
        Open: Internet Gateway
        See: Terraform-IGW

    Verify Route Table
        Open: Route Tables
        See: Public-RouteTable

Network Successfully Created





Important Terraform Commands
    Initialize
        terraform init
    Validate
        terraform validate
    Plan
        terraform plan
    Apply
        terraform apply
    Show
        terraform show
    State List
        terraform state list
    State Show
        terraform state show aws_vpc.myvpc
    Destroy
        terraform destroy

Assignment 1
    Create another subnet:
    10.0.2.0/24

Assignment 2
    Create private subnet.

Assignment 3
    Create two route tables.

Assignment 4
    Explore:
    terraform state list

Interview Questions
    What is VPC?
        A logically isolated network inside AWS.

    Why use Terraform for VPC?
        To automate infrastructure creation.

    What is Terraform State?
        A file that tracks infrastructure managed by Terraform.

    What is terraform.tfstate?
        State file storing resource information.

    What happens if state file is deleted?
        Terraform loses track of resources and may try to recreate them.

    Why should state files be protected?
        They can contain infrastructure details and sensitive metadata.


Infrastructure Lifecycle

Terraform Code
      ↓
terraform init
      ↓
terraform plan
      ↓
terraform apply
      ↓
AWS Resources Created
      ↓
terraform.tfstate Updated
      ↓
terraform destroy
      ↓
Resources Removed






1. What does VPC stand for?

A. Virtual Private Cloud
B. Variable Public Cloud
C. Virtual Public Cluster
D. Variable Private Cluster

2. Which Terraform file stores infrastructure state?

A. main.tf
B. variables.tf
C. terraform.tfstate
D. outputs.tf

3. Which command initializes Terraform providers?

A. terraform apply
B. terraform init
C. terraform state
D. terraform start

4. Which AWS component allows communication with the internet?

A. Security Group
B. Subnet
C. Internet Gateway
D. Route53

5. Which Terraform block is used to create AWS resources?

A. provider
B. variable
C. resource
D. output

6. Which command checks Terraform configuration syntax?

A. terraform validate
B. terraform verify
C. terraform inspect
D. terraform check

7. What CIDR block means “all networks”?

A. 10.0.0.0/16
B. 192.168.1.0/24
C. 172.16.0.0/12
D. 0.0.0.0/0

8. Which command previews infrastructure changes?

A. terraform preview
B. terraform validate
C. terraform plan
D. terraform status

9. What is the purpose of a subnet?

A. Create storage
B. Divide network into smaller networks
C. Store Terraform files
D. Install operating systems

10. Which file contains Terraform code?

A. main.tf
B. config.txt
C. aws.ini
D. app.json

11. What command creates actual infrastructure?

A. terraform init
B. terraform apply
C. terraform validate
D. terraform list

12. Which Terraform command removes infrastructure?

A. terraform remove
B. terraform delete
C. terraform destroy
D. terraform cleanup

13. Which AWS service provides isolated networking?

A. EC2
B. IAM
C. VPC
D. S3

14. What is the purpose of Route Tables?

A. Store passwords
B. Control network traffic routing
C. Manage IAM users
D. Create storage volumes

15. Which command shows resources tracked in state?

A. terraform resources
B. terraform state list
C. terraform track
D. terraform output

16. Which resource associates a subnet with a route table?

A. aws_route
B. aws_gateway
C. aws_route_table_association
D. aws_subnet_association

17. Why should terraform.tfstate not be edited manually?

A. It breaks provider installation
B. It may corrupt infrastructure tracking
C. It changes AWS region
D. It removes Terraform installation

18. What does this mean?
10.0.1.0/24

A. Route Table
B. Security Rule
C. CIDR Block
D. AMI ID

19. Which command displays full resource details from state?

A. terraform state show
B. terraform inspect
C. terraform show state
D. terraform details

20. What is the main advantage of Terraform?

A. Manual infrastructure creation
B. Infrastructure automation using code
C. Replacing AWS Console completely
D. Creating databases only