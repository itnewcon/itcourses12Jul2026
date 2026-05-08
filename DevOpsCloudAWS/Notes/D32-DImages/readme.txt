Docker Images

Learning Objectives
    Understand Docker Images
    Learn Dockerfile
    Build Custom Image
    Run container from custom image


Part 1 - Theory 
    What is Docker Image ?
        Docker Image = Blueprint of container

        Image is like a template.
        Container is a running instance of that template.

        Image -> Nginx
        Container -> Running Web Server

    What is Dockerfile ?
        Dockerfile = Instructions to build image

        We write steps like:
            Install software
            Copy files
            Run commands

        Docker executes them automatically

    Docker workflow
        Dockerfile -> docker build -> Image -> docker run -> Container



Part 2 - Hands On
    Create Custom Image

    We will build a simple website using NGINX.

    Step 1 - Create Project Folder
        $mkdir docker-demo
        $cd docker-demo

    Step 2 - Create HTML File
        $nano index.html
            <h1>Hello Vishal</h1>
            <p>My Docker Website</p>            

        ctr+o for save
        ctr+x for exit

    Step 3 - Create Dockerfile
        $nano Dockerfile

        Add:
            FROM nginx:latest
            COPY index.html /usr/share/nginx/html/index.html

        Expalnation:
        FROM    Base image        
        COPY    Copy file into container

    Step 4 - Build Image
        $ docker build -t my-nginx

        Image created successfully        

    Step 5 - Run Container
        docker run -d -p 80:80 my-nginx


    Step 6 - Test Website
        http://public-ip



Important Docker Commands
    List images
    $ docker images
    
    List containers
    $ docker ps
    
    Stop container
    $ docker stop CONTAINER-ID
    
    Remove image
    $ docker rmi my-nginx