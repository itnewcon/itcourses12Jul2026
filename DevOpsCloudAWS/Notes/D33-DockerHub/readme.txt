Docker Hub

Learning Objectives
    Understand Docker Hub
    Login to Docker Hub
    Push custom image
    Pull image from Docker Hub

Part 1 - Theory
    What is Docker Hub ?
    Docker provides Docker Hub, a cloud registry.

    Docker Hub is like GitHub, but for Docker Images
        Store images
        Share images
        Download images anywhere

    Developer → Build Image → Push to Docker Hub → Team pulls image

Hands-On
    Step 1 - CREATE Docker Hub account
        1. Go to Docker Hub website
        2. Sign up
        3. Create username
            vishaldevops

    Step 2 - Login from ternimal
        $ docker login

        username
        password

        Output:
            Login succeeded

    Step 3 - Check Local Image
        $ docker images

        my-nginx latest

    Step 4 - Tag Image
        $ docker tag IMAGE_NAME USERNAME/IMAGE_NAME:TAG

        Example:
            docker tag my-nginx vishaldevops/my-nginx:v1


    Step 5 - Push Image
        $ docker push vishaldevops/my-nginx:v1

        Image uploaded to Docker Hub

        Verify:
            Go to Docker Hub -> Repositories

    Step 6 - Pull Image ( from any machine )
        $ docker pull vishaldevops/my-nginx:v1

        Image downloaded

    Step 7 - Run PULLED Image
        docker run -d -p 80:80 vishaldevops/my-nginx:v1

        Open Browser:
            http://PUBLIc-IP

    Your website runs from Docker Hub image.


    Create Docker Hub account
    Login using CLI
    Build custom image
    Tag image
    Push image
    Pull image
    Run container