1. Install Java (JDK)
2. Install Maven
3. Install VS Code Extensions
    Extension Pack for Java
    Maven for Java

Create Maven Project
    Open VSCode
    Select folder: c:\maven-project

Create Maven Project
    ctrl + Shift + P

    Maven: create maven project

    maven-archetype-quickstart

    1.4

    com.example

    demo

    select destination folder: project folder


Run Project
    UNDERSTAND PROJECT STRUCTURE

You will see:

    maven-demo/
    ├── pom.xml
    ├── src/main/java/com/vishal/App.java
    └── src/test/java/

Run :
    Open App.java
        package com.example;

            /**
            * Hello world!
            *
            */
            public class App 
            {
                public static void main( String[] args )
                {
                    System.out.println( "Hello World!" );
                }
            }


    Update pom.xml
        <plugin>
          <artifactId>maven-jar-plugin</artifactId>
          <version>3.0.2</version>

            <configuration>
                <archive>
                <manifest>
                    <mainClass>com.example.App</mainClass>
                </manifest>
                </archive>
            </configuration>

        </plugin>


    Run button (top right)


Compile Project:
    Open Terminal
       RUN: mvn compile

       Output: [INFO] BUILD SUCCESS
    
Create JAR File
    Package Project
       RUN: mvn package

        Output in target/
            You will see:
                maven-demo-1.0-SNAPSHOT.jar

Run JAR File:
    RUN:    java -jar .\target\demo-1.0-SNAPSHOT.jar           

    