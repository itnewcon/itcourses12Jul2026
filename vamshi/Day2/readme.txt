Mini Hadoop Project on Cloud
    What You Will Build
        1 Master Node (Hadoop)
        Run HDFS + YARN
        Upload file
        Run a job (WordCount)


Step 1: Create Cloud Server (EC2)
    Go to AWS Console -> EC2 -> Launch Instance

    Configure:
        Name: hadoop-master
        OS: Ubuntu 22.04
        Instance: t3.medium
        Storage: 8 GB
        Key pair: Create (hadoop.pem)
        Security:
            Allow SSH (22)
            Allo all traffic
        
        Launch Instance

Step 2:Connect to Server
    download git for windows [ check gitbash while installing ]
    open gitbash and navigate to folder where you have hadoop.pem

    chmod 400 hadoop.pem
    ssh -i hadoop.pem ubuntu@<public-ip>

Step 3: Install Java
    sudo apt update
    sudo apt install openjdk-8-jdk -y
    java -version

Step 4: Download Hadoop
    wget https://downloads.apache.org/hadoop/common/hadoop-3.3.6/hadoop-3.3.6.tar.gz
    tar -xvzf hadoop-3.3.6.tar.gz
    mv hadoop-3.3.6 hadoop

Step 5: Set Environment Variables
    nano ~/.bashrc

    Add:
        export HADOOP_HOME=~/hadoop
        export PATH=$PATH:$HADOOP_HOME/bin:$HADOOP_HOME/sbin
        export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64

    Apply:
        source ~/.bashrc    

Step 6: Configure Hadoop (Simple Mode)
    cd ~/hadoop/etc/hadoop
    core-site.xml
        <configuration>
            <property>
                <name>fs.defaultFS</name>
                <value>hdfs://localhost:9000</value>
            </property>
        </configuration>
    hdfs-site.xml
        <configuration>
            <property>
                <name>dfs.replication</name>
                <value>1</value>
            </property>
        </configuration>
Step 7: Format Hadoop
    hdfs namenode -format

-----------------
    We need to Setup Passwordless SSH (Fix This)
        Step 1: Generate SSH Key (on your EC2)
            Run:
                ssh-keygen -t rsa

                Press Enter for all prompts (no password)

                ----------
                    When you run:

                    ssh-keygen -t rsa

                    It asks:

                    Enter file in which to save the key (/home/ubuntu/.ssh/id_rsa):
                    What YOU should do

                        Just press ENTER (don’t type anything)

                        Why?

                    Because default location is:

                    /home/ubuntu/.ssh/id_rsa

                    This is exactly where SSH expects the key.

                        Next it will ask:
                            Enter passphrase (empty for no passphrase):
                                Again → Press ENTER

                            Enter same passphrase again:
                                Again → Press ENTER
                ----------

        Step 2: Copy Key to Localhost
            cat ~/.ssh/id_rsa.pub >> ~/.ssh/authorized_keys

        Step 3: Fix Permissions
            chmod 700 ~/.ssh
            chmod 600 ~/.ssh/authorized_keys

        Step 4: Test SSH
            ssh localhost

            If it logs in without password, you're good

            Type:
                exit
        Step 5: Start Hadoop Again
            start-dfs.sh
------------------

Step 8: Start Hadoop
    start-dfs.sh
    start-yarn.sh
Step 9: Verify Services
    jps

    You should see:
        NameNode
        DataNode
        ResourceManager
        NodeManager
Step 10: Open UI (Browser)
    HDFS:
    http://<PUBLIC_IP>:9870

    YARN:
    http://<PUBLIC_IP>:8088

Step 11: Create Sample File
    nano sample.txt

    Add:

        hello hadoop
        hello cloud
        big data hadoop
Step 12: Upload File to HDFS
    hdfs dfs -mkdir /input
    hdfs dfs -put sample.txt /input

    Check:
        hdfs dfs -ls /input
Step 13: Run WordCount Job (IMPORTANT)
    hadoop jar $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount /input /output
Step 14: View Output
    hdfs dfs -cat /output/part-r-00000

Output:

    big 1
    cloud 1
    data 1
    hadoop 2
    hello 2

How to Explain This in Interview
    Say this confidently

        “In my practice, I set up a Hadoop cluster on cloud using AWS.
        I installed Hadoop, configured HDFS and YARN, uploaded sample data, and executed a MapReduce WordCount job.

        This helped me understand:

        HDFS storage
        YARN execution
        End-to-end data processing”

What You Learned
    Hadoop installation
    HDFS commands
    Job execution
    Real data processing

Important (Save Cost)

    After practice:

    Stop or terminate instance in        

















----------
SETUP Java

Step 1: Check if Java is Installed

Run:

java -version

If installed, you’ll see something like:

openjdk version "11.x.x"
🔴 If NOT Installed → Install Java
sudo apt update
sudo apt install openjdk-11-jdk -y
Step 2: Find Java Path

Run:

readlink -f $(which java)

Output will look like:

/usr/lib/jvm/java-11-openjdk-amd64/bin/java

Remove /bin/java → Final path:

/usr/lib/jvm/java-11-openjdk-amd64
Step 3: Set JAVA_HOME

Open Hadoop environment file:

nano $HADOOP_HOME/etc/hadoop/hadoop-env.sh

Find line:

# export JAVA_HOME=

Update it:

export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64

Save:

Press CTRL + X
Press Y
Press Enter
Step 4: Also Set Globally (IMPORTANT)
nano ~/.bashrc

Add at bottom:

export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
export PATH=$PATH:$JAVA_HOME/bin

Then run:

source ~/.bashrc
Step 5: Verify
echo $JAVA_HOME
Step 6: Start Hadoop Again
start-dfs.sh
✅ Expected Output

Now it should start:

NameNode
DataNode

Check:

jps
--------