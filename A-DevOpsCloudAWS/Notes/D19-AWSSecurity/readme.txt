AWS Security
    Security Groups vs NACL
    IAM roles for EC2

Learning Objectives:
    What AWS Security is
    What Security Groups are
    What Netwrok ACLs (NACLs) are
    Understand Security Groups vs NACL
    Learn AWS network security layers
    Configure Security Groups
    Understand NACL rules
    What IAM Roles are
    Create IAM Role for EC2
    Access AWS Services securely
    How EC2 securely accesses AWS services without storing passwords

Part 1 - Introduction to AWS Security
    Why Security is Important ?
        In cloud, your servers are exposed to the internet.

        If security is weak:
            Hackers can access server
            Data can be stolen
            Website can go down

        So AWS provides multiple layers of security
        AWS Protects:
            EC2
            S3
            RDS
            Lambda
            VPC
            Databases

            using multiple security layers.

    Security Layers in AWS
        Security Groups (Instance level)
        NACL (Subnet level)
        IAM (User access level)

    Internet -> Network ACL (Gate of Society)
                        Security Groups (Door Lock)
                                EC2 Instance
                                        IAM Role (Identity Card)

    
    Every layer protects your resources
    
Part 2 - What is Security Groups (SG) ?
        SG acts like a firewall for EC2 instance

        It controls:
            who can enter
            who can leave

        Think of it as:
            House
            Door
            Security Guard
            Only allowed people can enter

        SG Controls 
            Incoming traffic (Inboud)
                Laptop
                EC2
                
                Can laptop connect ?
                Security Group decides
                22 open - ssh and connect to remote server

            Outgoing Traffic (Outbound)
                EC2 -> Internet

                Can EC2 connect? SG decides

        Suppose EC2 hosts a website:
            website uses
                http - 80 - anywhere
                https - 443 - anywhere

            ssh uses
                port - 22 - Source is your IP

            SSH  -    22   - ALLOWED

            Visitors:
                HTTP - 80 - ALLOWED

            Hackers Port 3389
                Blocked         

        Key features:
            works at instance level
            allows only allowed traffic
            stateful

            SSH   22   allow
            HTTP 80    allow

        SG are stateful
            If request is allowed -> Response automatically allowed

            Laptop SSH EC2 
            reply from ec2 automatically allowed
            no extra rule needed
        
Part 3 - NACL (Network Access Control List)
        NACL works at subnet level
    
        Key Features
            Works at subnet level
            Stateless
            Need both inbound and outbound rules

        Allow  80   Allow
        Deny   22   Deny


        Stateless Meaning:
            You must allow both:
                Request
                Response

    
    Diff: SG and NACL

    Level       instance            subnet
    Type        stateful            Stateless
    Rules       Allow only          Allow + Deny
    User        Basic Security      Advanced control

    SG -> Security Guard at Door
    NACL -> Security Guard of entire building


IAM role for EC2
    IAM means ? Identity and Access Management
    IAM decides
        who can login, access AWS, create resources, delete resources, read S3, stop EC2

    EC2 wants to Read file from S3
    EC2 needs access key screte key, hence AWS provides IAM role
    temporarily receives the permission defined by the role, without storing long-terminal
    credentials



    What is IAM Role ?
        Instead of storing credentials inside EC2:
            We attach a role

            EC2 -> Access S3

        Why Use IAM Role ?
            Secure
            No passwords stored
            Best practice in DevOps

        
P1 - Configure SG
    Login to AWS Console
    Search EC2 (open ec2 dashboard)
    
    Step 1 - Open EC2
        Go to EC2 -> Instance
        Select you instance

    Step 2 - Edit SG
        Network and Security -> SGs -> Edit inbound rules or Create Security Groups (WebServerSG)

    Step 3 - Add Rules
        Inbound Rules
            SSH - 22 - Source anywhere 0.0.0.0/0

            add another rule
                HTTP - 80 - source (0.0.0.0/0) anywhere
                HTTPs - 443
    
        Outbound Rules
            Keep default
                All Traffic
                anywhere

        Click:
            Create SG
            Done


Part 4: Attach SG to EC2
    Open Instance
        select your ec2

    actions - on top right button
        security
            change security groups

    select: WebServerSG
    Save

    Done

Test SSH
    Open terminal

        cd Downloads
        chomod 400 mykey.pem [ only one user should have access to your file ]
        ssh -i mykey.pem ec2-user@your public ip

        

    Open browser
        http://public-ip

        website should open

    

What is NACL ?
    NACL means
    Network Access Control List
    it protects entire subnet

    Apartment Society gate
        Only approved vehicles enter
            Then each flat has its own lock

    Gate
        NACL

        Flat Door
            Security Group

    NACL Protects entire subnet
    not one EC2

    Subnet 
        EC2 - 1
        EC2 - 2
        EC2 - 3

    One NACL protects all three


    NACL controls
        Inbound
            Internet
            Subnet
        
        Outbound
            Subnet
            Internet
        
    NACL is Stateless
        Laptop -> EC2 Allowed

        Reply  -> Blocked

        unless you allow it separetely

        Inbound need rule
        Outbound need another rule


        Both directions need rules


Hands-On : View Existing NACL
    Step 1: EC2 Dashboard
    Step 2: Nw and Security -> Nw ACLs
        Default NACL

    Inbound Rules
    Outbound Rules
    Subnet Associations

    Inbound click
        Rule 100
        Allow All
        Rule *
        Deny

        AWS processes rules in ascending order
        The first matchine rule is applied
        * rule is default catch-all rule

    Edit Inbond Rule
        Add Port 80 Allow
        22 Allow
        Save

    Similarly Change Outbound Rules (Save)


    Suppose:
        Inobound 80 allowed
        Outbound 80 Denied

        Browser request reaches EC2 
        EC2 replies -> Blocked

        Website doesn't open directly because the response traffic is blocked
        This happens because NACL is stateless

    









Create IAM Role for EC2
    Step 1
        Open the AWS Console.
        Search for
        IAM

    Step 2
        Left menu
        Roles

        Click
        Create Role

    Step 3
        Trusted entity type
            Select
                AWS Service

            Use case
                EC2

            Click
                Next

    Step 4
        Choose a policy.

        Search and select:
            AmazonS3ReadOnlyAccess
        
        This allows the EC2 instance to read objects from S3 buckets.

        Click
            Next

    Step 5
        Role Name
            EC2S3ReadRole

        Click
            Create Role

        Done.

    Attach Role to EC2
        Go to
            EC2
            ↓
            Instances

        Select your instance.

        Click
            Actions
            ↓
            Security
            ↓
            Modify IAM Role

        Choose
            EC2S3ReadRole

        Click
            Update IAM Role

        Done.

    Verify the Role
        Connect to your EC2 instance.
        Run:
            aws sts get-caller-identity

    If the AWS CLI is installed on the instance and the IAM role is attached correctly,
    AWS returns information about the temporary identity being used. 

    This confirms the instance can obtain credentials through the IAM role.





