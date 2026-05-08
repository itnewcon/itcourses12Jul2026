Docker Basics

Learning Objectives
    Understand Docker Concept
    Install Docker
    Run Containers
    Execute commands inside container

Part 1 - Theory
    What is Docker ?
        Docker is a containerization tool.

        Earlier we used VM:
            Heavy
            Slow
            More memory

        Docker solves this:
            Lightweight
            Fast
            Portable

    What is Container ?
        Container = Lightweight package of app + dependencies

    Container is like a lunch box
    Everything needed is inside -> runs anywhere

    Docker Workflow
        Dockerfile -> Image -> Container

Part 2 - Hands On
    We will install on
        AWS EC2 (Amazon Linux)

    Step 1 - Connect to EC2
        ssh -i my-key.pem ec2-user@public-ip

    Step 2 - Install Docker
        sudo yum update -y
        sudo yum install docker -y

    Step 3 - Start Docker
        sudo systemctl start docker
        sudo systemctl enable docker

    Step 4 - Give permission
        sudo usermod -aG docker ec2-user

    Logout & reconnect SSH


    Step 5 - Verify docker
        docker --version


Part 3 - Run First Container

    Step 6 - Run Hello World
        $ docker run hello-world

    Output:
        Docker installed correctly
        Container executed


PART 4 – RUN UBUNTU CONTAINER
    STEP 7 – START UBUNTU
        $ docker run -it ubuntu

    Inside container:
        root@container-id:/#    

STEP 8 – RUN COMMANDS
    $ apt update
    $ ls

    Type to exit:
    $ exit

PART 5 – RUN NGINX WEB SERVER
    STEP 9 – RUN NGINX CONTAINER
        $ docker run -d -p 80:80 nginx

        Meaning
            Part	Meaning
            -d	    background
            -p	    port mapping
            nginx	image

STEP 10 – TEST IN BROWSER
    Open:
        http://PUBLIC-IP
        RESULT

    ✔ Nginx welcome page


IMPORTANT COMMANDS
    List containers
        docker ps
    List all containers
        docker ps -a
    Stop container
        docker stop CONTAINER-ID
    Remove container
        docker rm CONTAINER-ID

PRACTICE
    ✔ Install Docker
    ✔ Run hello-world
    ✔ Run Ubuntu container
    ✔ Run Nginx container
    ✔ Access website


COMMON ERRORS
    Permission denied
    Run:
        sudo usermod -aG docker ec2-user
        Docker not starting
        sudo systemctl start docker
        Website not opening

    Check:
        Port 80 open in Security Group


SUMMARY
    ✔ Docker basics
    ✔ Installed Docker
    ✔ Ran containers
    ✔ Hosted web server

INTERVIEW TIP
    “What is Docker?”
        ✔ Containerization tool

    “Difference between VM and Docker?”
        ✔ VM = heavy
        ✔ Docker = lightweight