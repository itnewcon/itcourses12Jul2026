AWS Storage

Learning Objectives
    What is Cloud Storage
    Understand AWS storage services
    Learn difference between EBS and S3
    Attach EBS volume to EC2 - Virtual Machine Server
    Create S3 bucket
    Upload files to S3

All these services are provided by
    Amazon Web Services.    

What is Cloud Storage?
    Cloud storage means storing files or data in remote servers 
    instead of local computers.

    Advantages:
        Scalable - increase storage 10GB -> 100 GB -> 1 TB
        Secure - data is protected using encryption
        Highly available - your data is stored across multiple systems
        Accessible from anywhere - laptop mobile office home using internet

    Cloud providers like Amazon Web Services offer different storage services.

    Two important ones are:
        • EBS  -  Purpose: Storage for EC2 servers
        • S3  - Storage for files and backups

Part 1 : EBS – Elastic Block Store
    EBS is block storage used with EC2 servers or EC2 virtual machines.
    Hard disk for EC2 Server
        Computer - EC2
        HardDisk - EBS     

    Key features of EBS
        Used with EC2 instances
        Acts like a disk drive - linux server sees EBS as disk  /dev/xvdf
        High Performance - Good for: databases, applications, os
        Data persists even if instance stops - Data remains even if EC2 stops

    EC2 running database → store data in EBS
        Database  -> why EBS ? Fast disk access
        Application data ->  why EBS ? Persistent storage
        Linux Filesystem -> Mounted as disk


Part 2 : S3 – Simple Storage Service
    S3 is object storage.

    It stores files as objects inside containers called buckets.
    Real Life	    AWS
    Folder	        Bucket
    File	        Object

    Examples of files stored in S3:
        • Images
        • Videos
        • Backup files
        • Website files
        • Logs, PDFs


    Key Features of S3
        unlimited storage, very large storage capacity
        highly durable - AWS stores multiple copies of data
        used for backups and static websites - websites can be hosted in S3
        accessible via internet - https://bucket-name.s3.amazonaws.com/file.jpg

        Why S3 ?
            Image storage   -  Cheap and Scalable
            backups         - Durable
            Logs            - Central Storage
            Static websites - Internet accessible


    Difference Between EBS and S3
        Feature	        EBS	                S3
        Type	        Block Storage	    Object Storage
        Used with	    EC2 instances	    Internet-based storage        
        File access	    Mounted as disk	    Access via URL/ API
        Best for	    Databases	        Images, backups  
        Performance     hig-Speed Disk      File Storage
        Structure       Filesystem blocks   Objects

    EBS ?
        Attach to server

    S3 ?
        Store Files Online

    




Practical 1 – Attach EBS Volume to EC2
    Step 1 – Open EC2 Dashboard
        Login to AWS Console.
        Goto Services -> EC2

        Open Volumes:
            From Left menu: Elastic Block Store -> Volumes
            Select Volumes from left menu

    Step 2 – Create EBS Volume
        Click: Create Volume

        Configure:
            Size → 10 GB
            Type → gp2 (default)
            Select same Availability Zone as EC2 instance.
            Note: EBS and EC2 must be in same Availability Zone.
                Same zone for EC2 and EBS e.g. ap-south-1a

        Click Create Volume.

    Step 3 – Attach Volume to EC2
        Select the volume.
            Click: Actions → Attach Volume

        Choose your EC2 instance.
        Device name example:
            /dev/xvdf

        Click Attach.

    Step 4 – Connect to EC2 Server
        Open terminal:
            ssh -i deveops-key.pem ec2-user@16.112.57.148

    Step 5 – Check Attached Disk
        Run command:
            lsblk

        You will see new disk like:
            xvdf   
            xvda 

Step 6 – Format the Disk

    Create filesystem:
       > sudo mkfs -t ext4 /dev/xvdf

        mkfs  -   make filesystem
        ext4 - linux filesystem
        /dev/xvdf   - EBS disk

Step 7 – Create Mount Directory
    > sudo mkdir /data            

Step 8 – Mount the Volume
    > sudo mount /dev/xvdf /data

    Check mounted disk:
    >    df -h
        You should see mounted disk.

    Now EBS is attached successfully. 

Practical Understanding
    EC2 server uses EBS disk
    Files stored inside /data
    Data persists even after reboot


    What you need ?
        EC2 - Ubuntu - note which zone you are creating EC2 server
        EBS Volume - Choose Instance - EC2 Server

        Gitbash - ssh to connect to Server

        # Check Attached Disk
        ubuntu@ip-172-31-16-101:~$ lsblk
            NAME         MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
            loop0          7:0    0 28.2M  1 loop /snap/amazon-ssm-agent/13009
            loop1          7:1    0   74M  1 loop /snap/core22/2411
            loop2          7:2    0 48.4M  1 loop /snap/snapd/26382
            nvme0n1      259:0    0    8G  0 disk
            ├─nvme0n1p1  259:1    0  6.9G  0 part /
            ├─nvme0n1p13 259:2    0 1023M  0 part /boot
            ├─nvme0n1p14 259:3    0    4M  0 part
            └─nvme0n1p15 259:4    0  106M  0 part /boot/efi

        *** nvme1n1      259:5    0   10G  0 disk ***

        # Format disk
        ubuntu@ip-172-31-16-101:~$ sudo mkfs -t ext4 /dev/nvme1n1
            mke2fs 1.47.2 (1-Jan-2025)
            Creating filesystem with 2621440 4k blocks and 655360 inodes
            Filesystem UUID: 53abecc1-1757-4c39-b6e9-cb2cdcbf0f53
            Superblock backups stored on blocks:
                    32768, 98304, 163840, 229376, 294912, 819200, 884736, 1605632

            Allocating group tables: done
            Writing inode tables: done
            Creating journal (16384 blocks): done
            Writing superblocks and filesystem accounting information: done

        ubuntu@ip-172-31-16-101:~$ ls

        # Creating Mount Directory
        ubuntu@ip-172-31-16-101:~$ sudo mkdir /data

        # Mount Volume
        ubuntu@ip-172-31-16-101:~$ sudo mount /dev/nvme1n1 /data
        ubuntu@ip-172-31-16-101:~$ df -h
            Filesystem       Size  Used Avail Use% Mounted on
            /dev/root        6.7G  2.1G  4.6G  31% /
            tmpfs            455M     0  455M   0% /dev/shm
            tmpfs            182M  900K  181M   1% /run
            efivarfs         128K  3.1K  120K   3% /sys/firmware/efi/efivars
            tmpfs            455M     0  455M   0% /tmp
            none             1.0M     0  1.0M   0% /run/credentials/systemd-journald.service
            none             1.0M     0  1.0M   0% /run/credentials/systemd-resolved.service
            /dev/nvme0n1p13  989M   96M  826M  11% /boot
            /dev/nvme0n1p15  105M  6.3M   99M   7% /boot/efi
            none             1.0M     0  1.0M   0% /run/credentials/systemd-networkd.service
            none             1.0M     0  1.0M   0% /run/credentials/getty@tty1.service
            none             1.0M     0  1.0M   0% /run/credentials/serial-getty@ttyS0.service
            tmpfs             91M  8.0K   91M   1% /run/user/1000

            /dev/nvme1n1     9.8G  2.1M  9.3G   1% /data


        mv /manmohan.txt /data/renamed.txt











Tested:
kccvi@yuvan MINGW64 ~/Downloads
$ ssh -i myubuntukey.pem ubuntu@13.49.44.228
Welcome to Ubuntu 26.04 LTS (GNU/Linux 7.0.0-1004-aws x86_64)

 * Documentation:  https://docs.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Fri May 22 11:46:06 UTC 2026

  System load:  0.0               Temperature:           -273.1 C
  Usage of /:   33.8% of 6.61GB   Processes:             121
  Memory usage: 30%               Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 172.31.32.70


Expanded Security Maintenance for Applications is not enabled.

33 updates can be applied immediately.
28 of these updates are standard security updates.
To see these additional updates run: apt list --upgradable

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


Last login: Fri May 22 11:34:40 2026 from 49.36.33.37
ubuntu@ip-172-31-32-70:~$ lsblk
NAME         MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
loop0          7:0    0 28.2M  1 loop /snap/amazon-ssm-agent/13009
loop1          7:1    0 48.4M  1 loop /snap/snapd/26382
loop2          7:2    0   74M  1 loop /snap/core22/2411
nvme0n1      259:0    0    8G  0 disk
├─vme0n1p1  259:1    0  6.9G  0 part /
├─vme0n1p13 259:2    0 1023M  0 part /boot
├─vme0n1p14 259:3    0    4M  0 part
└─vme0n1p15 259:4    0  106M  0 part /boot/efi
nvme1n1      259:5    0   11G  0 disk
ubuntu@ip-172-31-32-70:~$ sudo mkfs -t ext4 /dev/nvme1n1
mke2fs 1.47.2 (1-Jan-2025)
Creating filesystem with 2883584 4k blocks and 720896 inodes
Filesystem UUID: 3b48ff0c-c1fe-4187-8978-715b48cbeee5
Superblock backups stored on blocks:
        32768, 98304, 163840, 229376, 294912, 819200, 884736, 1605632, 2654208

Allocating group tables: done
Writing inode tables: done
Creating journal (16384 blocks): done
Writing superblocks and filesystem accounting information: done

ubuntu@ip-172-31-32-70:~$ ls
ubuntu@ip-172-31-32-70:~$ sudo mkdir data
ubuntu@ip-172-31-32-70:~$ ls
data
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$ sudo mount /dev/nvme1n1 data/
ubuntu@ip-172-31-32-70:~$ df -h
Filesystem       Size  Used Avail Use% Mounted on
/dev/root        6.7G  2.3G  4.4G  34% /
tmpfs            455M     0  455M   0% /dev/shm
tmpfs            182M  924K  181M   1% /run
efivarfs         128K  3.1K  120K   3% /sys/firmware/efi/efivars
tmpfs            455M     0  455M   0% /tmp
none             1.0M     0  1.0M   0% /run/credentials/systemd-journald.service
none             1.0M     0  1.0M   0% /run/credentials/systemd-resolved.service
/dev/nvme0n1p13  989M   96M  826M  11% /boot
/dev/nvme0n1p15  105M  6.3M   99M   7% /boot/efi
none             1.0M     0  1.0M   0% /run/credentials/systemd-networkd.service
none             1.0M     0  1.0M   0% /run/credentials/getty@tty1.service
none             1.0M     0  1.0M   0% /run/credentials/serial-getty@ttyS0.service
tmpfs             91M  8.0K   91M   1% /run/user/1000
/dev/nvme1n1      11G  2.1M   11G   1% /home/ubuntu/data
ubuntu@ip-172-31-32-70:~$ ls
data
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$ touch file1.txt
ubuntu@ip-172-31-32-70:~$ echo Hello DevOps >> file1.txt
ubuntu@ip-172-31-32-70:~$ ls
data  file1.txt
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$
ubuntu@ip-172-31-32-70:~$

ubuntu@ip-172-31-32-70:~$ sudo chmod 775 data
ubuntu@ip-172-31-32-70:~$ mv file1.txt data/
mv: cannot create regular file 'data/file1.txt': Permission denied
ubuntu@ip-172-31-32-70:~$ sudo chown -R ubuntu:ubuntu data
ubuntu@ip-172-31-32-70:~$ cp file1.txt data/
ubuntu@ip-172-31-32-70:~$ cd data/
ubuntu@ip-172-31-32-70:~/data$ ls
file1.txt  lost+found
ubuntu@ip-172-31-32-70:~/data$ Connection to 13.49.44.228 closed by remote host.
Connection to 13.49.44.228 closed.














Upload File to S3
    What is S3 ?
        AWS means Simple Storage Service

        It is used to store:
            Images
            Videos
            Backups
            Logs
            Website Files
            Documents

    You can think of S3 like: Google Drive, Dropbox, Online hard disk
    But for cloud applications.


    Step 1 - Login to AWS
        Go to: AWS Console
        AWS Account
        IAM user credentials
        You will see AWS Dashboard

    Step 2 - Open S3 Service
        At the top search bar: Type S3 -> Click: Amazon S3
    
        Open S3 Dashboard
            Laptop Folder -> Stores Files
            S3 Bucket -> Stores Files in Cloud
        
    Step 3 - Create Bucket
        Click : Create bucket 
        Enter name: devops-demo-bucket-123
        Note: Bucket names must be globally unique, lowercase only, no spaces
            my-demo-bucket-001
            company-backup-data
            student-project-files

            Bad examples:
                MyBucket
                demo bucket
                bucket@123

    Step 4 - Choose Regions (same region)
        Example: Asia Pacicfic
        Keep: EC2, EBS, S3 in the same region for better speed and lower cost

    Step 5 - Keep Default Settings
        Leave all settings to default
        Scroll down
        Click: Create Bucket

        Your bucket is now created.

    Step 6 - Open the Bucket to Upload file to S3
        Click your bucket name:devops-demo-bucket-123
        
        You are now inside the bucket.
        Currently it is empty.
        
    Step 7 - Upload file to S3
        Note: Open your bucket
    
        click upload -> Add file index.html ...[ choose file from your computer ]
        Click -> upload

        File is now stored in S3.

    Step 8 - Verify uploaded file
        Inside the bucket you will now see:
            index.html

        click the file name:
            file details
            storage class
            permissions
            object URL

        Note: By default files are private

        To access Files from browser    
    Step 9 - Make File public
        Go to Permissions
            Edit -> block public access
            uncheck block public access 
            Save

        Click on the File 
            Permission
                    If you see:
                        Bucket owner enforced
                        then ACLs are disabled.
                        
                        That is why:
                            Make public

                        button is missing.

                    ACL enabled
        
        Now go back to file and
        Select uploaded file: index.html
        Click:
            Actions -> Make public -> Confirm

            https://bucketname.s3.amazonaws.com/file

    Step 10 - Open File using URL
        Your file URL looks like this : https://bucketname.s3.amazonaws.com/file
        past this in browser

In real companies:

    • EC2 runs applications, APIs, websites
    • EBS stores database files, OS files, application data
    • S3 stores images, logs, backups, videos, reports 

    Example architecture:
        User → Web App (EC2) → Database (EBS) → Images (S3)


    Suppose you open amazon.com

    what happens ?
        EC2 -> RUns website application
        EBS -> Stores application data
        S3 -> Stores: product images, invoices, backups, logs

    Bucket : container for files
    Object : every file in S3 is called an: object
    Region: Physical AWS location (Mumbai, Singapore, US East)        

Best Practices
    Delete unused volumes - EC2, EBS, S3 buckets
    Delete unused S3 buckets
    Monitor billing dashboard        

Mini Hands-On Practice

    Practice this:

    Task
        Create bucket

        Upload:
            hello.txt
        Make public
        Open URL in browser
        Delete file
        Delete bucket

    Repeat 2–3 times.

    That builds confidence.

Today we learned:
    AWS storage services
    Difference between EBS and S3
    Attached EBS to EC2
    Mounted disk in Linux
    Created S3 bucket
    Uploaded files

Now you understand AWS storage fundamentals.