AWS Security
    Security Groups vs NACL
    IAM roles for EC2


Learning Objectives:
    Understand Security Gruoups vs NACL
    Learn AWS network security layers
    Configure Security Groups
    Understand NACL rules
    Create IAM Role for EC2
    Access AWS Services securely

Part 1 - 
    Why Security is Important ?
        In cloud, your servers are exposed to the internet.

        If security is weak:
            Hackers can access server
            Data can be stolen
            Website can go down

        So AWS provides multiple layers of security

    Security Layers in AWS
        Security Groups (Instance level)
        NACL (Subnet level)
        IAM (User access level)

    Security Groups (SG)
        SG acts like a firewall for EC2 instance

        Key features:
            works at instance level
            allows only allowed traffic
            stateful

            SSH   22   allow
            HTTP 80    allow

        If request is allowed -> Response automatically allowed

    NACL (Network Access Control List)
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
    What is IAM Role ?
        Instead of storing credentials inside EC2:
            We attach a role

            EC2 -> Access S3

        Why Use IAM Role ?
            Secure
            No passwords stored
            Best practice in DevOps

        
P1 - Configure SG
    Step 1 - Open EC2
        Go to EC2 -> Instance
        Select you instance

    Step 2 - Edit SG
        Security -> SGs -> Edit inbound rules

    Step 3 - Add Rules
        SSH - 22
        HTTP - 80
    
    Open browser
        http://public-ip

        website should open

    





















