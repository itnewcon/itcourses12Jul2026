Day 27 – Jenkins Jobs
    What you will do today
        Create your first Jenkins job
        Connect GitHub code
        Build a Java project using Maven

SIMPLE UNDERSTANDING
    Think like this:
        You push code → Jenkins automatically builds it

        That “automation task” = Jenkins Job

STEP 0 – IMPORTANT CHECK (DO THIS FIRST)

    Open Jenkins:
        http://YOUR-EC2-IP:8080

        If dashboard opens continue
        If not → tell me

STEP 1 – INSTALL REQUIRED TOOLS (ONE TIME SETUP)
    Go to:
        Manage Jenkins → Global Tool Configuration

    1. Add JDK (Java)
        Find JDK section

        Click:
            Add JDK

        Fill:
            Name: jdk17
            Check: Install automatically
            Version: Java 17

    2. Add Maven
        Find Maven section

        Click:
            Add Maven

        Fill:
            Name: maven3
            Check: Install automatically
            Click Save

STEP 2 – INSTALL GIT (ON EC2 SERVER)
    Go to your EC2 terminal:
        sudo yum install git -y

    Check:
        git --version

STEP 3 – CREATE NEW JOB
    Go to Jenkins dashboard:
        Click New Item

    Fill:
        Name: maven-build-job
        Select: Freestyle Project
    
    Click OK

STEP 4 – CONNECT GITHUB
    Scroll to:
        Source Code Management

    Select:
        Git

    Now enter:
        https://github.com/your-username/maven-project.git

    Important:
        Your repo must be public
        OR you need credentials (we can do later)

STEP 5 – ADD BUILD STEP (MAVEN)
    Scroll down → Build section

    Click:
        Add build step

    Select:
        Invoke top-level Maven targets

    Now fill:
        Maven Version: maven3

    Goals:
        clean package

STEP 6 – SAVE JOB
    Click:
        Save

STEP 7 – BUILD PROJECT
    Click:
        Build Now

STEP 8 – CHECK OUTPUT
    Click build number:
        #1 → Console Output

    You should see:
        Git cloning
        Maven downloading dependencies
        Build SUCCESS

FINAL RESULT
    Jenkins pulled code from GitHub
    Maven compiled project
    .jar file created






