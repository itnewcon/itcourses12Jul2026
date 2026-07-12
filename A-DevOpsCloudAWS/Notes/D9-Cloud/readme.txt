Cloud Computing Fundamentals

Learning Objectives
    Understand what Cloud Computing is
    Understand IaaS, PaaS, SaaS
    Get overview of AWS
    Create AWS Free Tier account
    Explore AWS Console

PART 1 – THEORY
    What is Cloud Computing?
        Earlier, companies used to buy physical servers.
            Expensive
            Maintenance cost [ 24/7 electricity ]
            Hardware failure
            Space required
        
        cloud computing solves this.

        Cloud Computing = Using servers, storage, databases, networking 
        over the internet instead of owning physical hardware

        Instead of Buying 10 servers, you Rent servers from cloud provider.

        Pay only for what you use.


    Popular Cloud Providers
        Amazon Web Services
        Microsoft Azure
        Google Cloud

    Cloud Service Models
        IaaS – Infrastructure as a Service
            You manage: OS, Applications, Runtime
            Provider manages: Hardware, Network

            Example:
                AWS EC2
                
                AWS Console: Search EC2
           
            You get virtual server
            
        PaaS – Platform as a Service
            You manage: Application code
            Provider Manges: OS, Runtime, Infrastructure

            Example:
                AWS Elastic Beanstalk

        SaaS – Software as a Service
            You just use software.
            Provider manages everything.

            Examples:
                Gmail
                Zoom
                Microsoft 365

        Model	Control Level	Example
        IaaS	High	        EC2
        PaaS	Medium	        Elastic Beanstalk
        SaaS	Low	            Gmail


    AWS Overview
        What is AWS ?
            Amazon Web Services launched by Amazon

        Why AWS is Popular?
            Global infrastructure
            Secure
            Pay-as-you-go
            200+ services


    Important AWS Services
        Service	    Purpose
        EC2	        Virtual Server
        S3	        Storage
        IAM	        User management
        RDS	        Database
        VPC	        Networking    


PART 2 – HANDS-ON
    Now we create AWS account and explore console

    Practical 1 – Create AWS Free Tier Account
        Personal email
        valid phone number
        UPI/Debit/Credit card (for verification)

        Step 1 – Go to AWS Website
            Open browser
                Search: AWS Free Tier

        Step 2 – Click “Create a Free Account”

        Step 3 – Enter Details
            Fill:
                Email
                Password
                Account name

        Step 4 – Add Contact Information
            Choose:
                Personal account
                Fill address and phone number.

        Step 5 – Add Payment Information
            Enter card details.
            Important:
                AWS may charge small verification amount and refund.

        Step 6 – Phone Verification
            Enter OTP received.  

        Step 7 – Choose Support Plan
            Select:
                Basic Support (Free)    

        Step 8 – Login to AWS Console
            Click:
                Sign in to Console     
                Root User
                Password
            
    Practical 2 - AWS Console Tour

        1 - Region Selection
                Top-right corner → Select region.

            Example:
                US East (N. Virginia)
                Asia Pacific (Mumbai)

            Important:
                Resources are region-specific.

        2 - Services Menu
            Click:
                “Services”

            You will see categories:
                Compute
                Storage  - S3
                Database - RDS
                Networking - VPC
                Security  

        3 - Explore EC2
            Search:
                EC2

            Click:
                EC2 Dashboard

            You will see:
                Instances
                Security Groups
                Key Pairs
                Volumes        

        4 - Explore S3
            Search: S3
            Click: S3 Dashboard
            Used for: Object storage.

        5 - Explore IAM
            Search:   IAM
            Used for:  User & permission management.

            Search Bar	    Quickly find services
            Region	        Select location
            Account Menu	Billing & security
            CloudShell	    Browser terminal      

    Mini Practice Task

    After login:              
        Change region
        Open EC2 dashboard
        Open S3 dashboard
        Open IAM dashboard

        Do not create resources yet (to avoid charges).
        

    Free Tier Warning

    Always:
        Stop EC2 instances
        Delete unused resources
        Monitor billing dashboard

