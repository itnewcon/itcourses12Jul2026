Networking Basics

Learning Goals
    Understand IP Address
    Understand DNS
    Understand Ports
    Learn TCP/IP basics
    Understand HTTP vs HTTPS
    Use networking troubleshooting commands

What is an IP Address?
    Every device connected to a network has a unique address.
    That address is called an IP Address.

    Just like your home has a house number
    Every computer/server has an IP number

    192.168.1.10

    Types of IP
    Type	        Meaning
    Public IP	    Used on Internet
    Private IP	    Used inside local network  

    When deploying app on cloud:
        Server gets public IP
        Users access app using IP or domain   

What is DNS? 
    Humans remember names easily
    Computers understand numbers

    DNS converts:
        google.com -> 142.250.x.x

        DNS = Domain Name System

    When you type:
        amazon.com 
        DNS converts it into IP address

        If DNS fails:   Website not accessible
                        Even if server is running.

What are Ports?
    IP address identifies the machine.
    Port identifies the service inside the machine  

    Common Ports

    Port	Service
    22	    SSH
    80	    HTTP
    443	    HTTPS
    3306	MySQL  

    One server can run:
        Website (Port 80)
        SSH (Port 22)
        Database (Port 3306) 

    Same IP — different ports

What is TCP/IP?
    TCP/IP is communication protocol used on internet.        

    TCP - Transmission Control protocol 
        Reliable
        Ensures data reaches properly
        Error checking

    IP - Internet protocol
        Handles addressing (IP address)

    IP - Where to send
    TCP - how to send safely     

HTTP vs HTTPS
    HTTP
        Full form: HyperText Transfer Protocol

        Not secure
        Data sent in plain text
        Uses port 80    

    HTTPS
        Secure version of HTTP
        Data encrypted
        Uses SSL/TLS
        Uses port 443

    Production websites always use HTTPS for security & data protection

Practical 1 - Ping
    Check if server is reachable

    Open CMD
    Run:
        > ping google.com

    What It Shows:
        Response time
        Packet loss
        Connectivity status

    Ctr + c - stop ping

Practical 2 – curl
    Get data from website/server

    > curl http://example.com    

    What It Shows:
        Website HTML content

    Check HTTP Headers
        > curl -I http://example.com

    Check HTTPS
        > curl -I https://example.com

        > curl https://jsonplaceholder.typicode.com/posts/1

    Notice: Port 443 used

Practical 3 - netstat
    Check open ports & active connections
        > netstat -tuln

        listening ports
        TCP/UDP connections

    if netstat is not available:
        > ss -tuln
    
Practical 4 – traceroute
    See path taken to reach destination
        > traceroute google.com

    What It Shows:
        Number of hops
        Route path
        Network delays            

    you can install it : on terminal ? sudo apt install traceroute

Assignment:
    Ping any website
    Use curl to check headers
    Check open ports
    Run traceroute

Troubleshooting Tips (Very Important)
    If website not opening:
        Ping domain
        Check DNS
        Check port open
        Check service running

Real DevOps Connection

    Daily DevOps Networking Tasks:

    Check server connectivity
    Verify ports open
    Debug DNS issues
    Test API using curl
    Monitor network latency

Networking is core DevOps skill.