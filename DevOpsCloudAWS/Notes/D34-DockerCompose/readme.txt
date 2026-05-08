Docker Compose

where you run multiple containers together

Learning Objectives:
    Understand Docker Compose
    Run multi-container apps
    Use docker-compose.yml
    manage services (app+database)

Part 1 - Theory 
    What is Docker Compose
        Docker Compose = Tool to run multiple containers together

        Till now we ran one container:
            docker run nginx
        But real apps need:
            Frontend
            Backend
            database

        Running them manually is difficult
            Docker Compose solves this.

    Example Architecture
        App (Node/Java) -> Database (MySL)

    Docker Compose File
        docker-compose.yml

    We define all services in one file and run everything with one command

    Workflow:
        docker-compose.yml -> docker-compose up -> Mutliple containers start


Hands-on (multi container app)
    We will create:
        Web app
        MySQL database

    Step 1 - Create Project Folder
        $ mkdir compose-demo
        $ cd compose-demo

    Step 2 - Create docker-compose.yml
        $ nano docker-compose.yml

        Add this:
            version: '3'

            services:
                web:
                    image: nginx
                    ports:
                        - "80:80"

                db:
                    image: mysql:5.7
                    environment:
                        MYSQL_ROOT_PASSWORD: root

        Section	        Meaning
        services	    Containers
        web         	Nginx server
        db	            MySQL database
        ports	        Port mapping
        environment	    DB password                

Step 3 - Run Docker Compose
    $ docker-compose up -d

    Web container started
    DB container started

Step 4 - Verify Containers
    $ docker ps

    You will see:
        nginx
        mysql

Step 5 - Test Web App
    Open browser:
        http://public-ip

    Nginx page visible

Step 6 - Stop Containers
    docker-compose down

    



