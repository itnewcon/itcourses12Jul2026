CloudWatch

Enable EC2 monitoring
Create alarms

Learning Objectives
    1. Understand CloudWatch
    2. Monitor EC2 performance
    3. Understand metrics (CPU, memory etc.)
    4. Create alarms
    5. Get alerts when something goes wrong

Part 1 - What is CloudWatch ?
    CloudWatch is a monitoring and logging service
        it helps you track:
            Server Performance
            Application logs
            System health
        

    Imagine your server is running in the cloud:
    How do you know ?
        CPU is high
        Server is down
        Traffic is increasing

    We use CloudWatch to monitor everything

    What can CloudWatch Monitor ?
        Metrics ?
            Metrics are numerical data
                Examples:

                CPU Utilization     Server Load
                Network in/Out      Data transfer
                Disk Read/Write     Storage usage

            
        logs
            Application logs:
                Errors
                Requests
                Debug messages

        Alarms
            Alarms notify when something crosses limit

            Example:
                CPU > 80% -> send alerts

            
        if CPU > 80%
            Trigger Auto Scaling
            Add More Servers

    
EC2 Instance - You NEED a Server
    CloudWatch monitors resources like EC2.

So you must have at least 1 EC2 instance running.

    If You Don’t Have EC2 → Create One
    Step 0 – Create EC2 Instance

    Step 1 – Open EC2
        Login → Search:
        EC2
        Click Launch Instance

    Step 2 – Basic Configuration
        Name:
        cloudwatch-server

        AMI:
        Amazon Linux

        Instance Type:
        t2.micro (Free Tier)

    Step 3 – Key Pair

        Create key:
            cloudwatch-key.pem
            Download and save.

    Step 4 – Security Group
        Allow:
            SSH (22)
            HTTP (80)

    Step 5 – Launch Instance
        Click:
        Launch → Wait → Status = Running

    Step 6 – Copy Public IP

        Example:
        13.234.100.25
        Now you are ready for CloudWatch practicals

Hands-On Practical
    p1 - Enable EC2 monitoring
        Step 1 - Open EC2 Dashboard
            Go to AWS -> EC2 -> Instances

            Select your running instance
            
        Step 2 - Enable Detailed Monitoring
            Click: Actions -> Monitor -> Enable Detailed Monitoring
        
        Defaut monitoring -> 5 minutes
        Detailed monitoring -> every 1 minute

    p2 - View Metrics in CloudWatch
        1. Search: CloudWatch
        2. Click: Metrics
        3. Select:  EC2 -> Per Instance Metrics

        4. Click your instance ID
            What you see:
                CPU Utilization
                Network in/out
                Disk read/write
        The graphs shows you how busy our server is.
        