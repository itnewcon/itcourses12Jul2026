Maven
    Build Java app
    Generate war/ jar files


Learning Objectives
    Understand Maven
    Learn Project structure
    Build Java Application
    Generate Jar/War files
    Prepare CI/CD pipelines

    
What is Maven ?
    Maven is a build automation tool for java project

    Before Maven, developers manually:
        Compile code
        Manage dependencies
        Create JAR/WAR

    With Maven:
        One command buiilds everything
        Dependencies auto-managed
        Standard structure

What Maven Does ?
    Compiles code
    Download libraries
    Runs tests
    Creates JAR/WAR

Maven Project Structure
    project/
    ├── src/
    │   ├── main/java
    │   └── test/java
    ├── pom.xml            


What is pom.xml
    POM = project object model

    It contains:
        project details
        dependencies
        build configuration


Pre-requisites
    Install Java (JDK)
        CMD:> java --version

    Install Maven
        Download maven -> Extract -> Set PATH
    
        mvn --version


Hands on Practical
    Create Maven Project

        mvn archetype:generate

        groupid:  com.narendra
        artifactid: maven-demo

        project created.
        
    maven-demo/
        pom.xml
        src/main/java/App.java

    Build Project
        mvn compile
    
        Java code compiled
    
    Create JAR File
        mvn package

        OUTPUT:
            target/maven-demo-1.0.jar

        Run JAR:
            java -jar target/maven-demo-1.0.jar

    Add Dependencies:
        pom.xml
            <dependencies>
                <dependency>
                    <groupId>junit</groupId>
                    <artifactId>junit</artifactId>
                    <version>4.12</version>
                </dependency>
            </dependencies>

        Run:
            mvn compile

        Maven auto-downloads dependency