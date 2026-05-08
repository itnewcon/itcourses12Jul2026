Part 0 - Learning Objectives
    What is Flutter
    How Flutter works
    Flutter SDK overview
    Android vs iOS build pipeline

    Practical
        Install Flutter SDK
        Install Android Studio
        Install VS Code
        Run:
            flutter doctor

        create project
            flutter create hell_app
        run on emulator/ real device

        modify main.dart

        Final Outcome: First working flutter app

Part 1 - Create Project in VSCode
    Step 1 : Install Flutter SDK
        - Google Download Flutter SDK (Windows)
            https://docs.flutter.dev/install/manual

        - Extract [ c:\flutter ]
        - Add flutter to PATH
            Search "Environment Variables"
            Edit PATH
            Add:
                New -> c:\flutter\bin
            
            Note: ANY CMDS open already, close it

        - Open CMD 
            flutter --version

            if version appears, installed successfully
    
    Step 2 : Install VS Code
        Download and install

    Step 3: Install Flutter and Dart extensions in VSCode
        Open VSCode -> Extensions - > Search:
            Flutter
            Dart

            Install both
    Step 4: Install Android Studio (For Emulator)
        Download: Android Studio    
            During installation
                SDK
                Emulator
            
Part 3 - Check Everything
    Open CMD
        flutter doctor

        Fix all red errors
            visual studio errors - optional [ for desktop apps only ]
                open - https://visualstudio.microsoft.com/downloads/
                Select - Community

            Android Toolchain -   Verify SDK Path (Important)
                Usually installed at:
                C:\Users\<your-username>\AppData\Local\Android\Sdk

                Now run:
                    flutter config --android-sdk "C:\Users\<your-username>\AppData\Local\Android\Sdk"
                Then:
                    lutter doctor

                If gives issues:
                ****
                Step 1: Find Your Android SDK Path

                    Default location is usually:

                    C:\Users\<your-username>\AppData\Local\Android\Sdk
                        To confirm:
                            Open Android Studio
                            Go to Settings
                            Go to Android SDK
                            Copy the Android SDK Location

                Step 2: Set Environment Variables in Windows
                    1. Open Environment Variables
                        Press Win + R

                    Type:
                        sysdm.cpl
                        Go to Advanced
                        Click Environment Variables

                    2. Add ANDROID_HOME
                        Under User variables, click New
                            Variable name	Variable value
                            ANDROID_HOME	C:\Users\YourName\AppData\Local\Android\Sdk
                            Click OK.

                    3. Add to PATH (Very Important)
                    Find the variable named Path under User variables → Click Edit → Click New
                    Add these:
                        %ANDROID_HOME%\platform-tools
                        %ANDROID_HOME%\emulator
                        %ANDROID_HOME%\cmdline-tools\latest\bin

                    Click OK → OK → OK.

                Step 3: Restart Everything
                    Close ALL terminals
                    Close VS Code (if open)
                    Open a new Command Prompt
                    Run:
                        flutter doctor

                Step 4: Accept Licenses

                    If SDK is detected, run:
                    flutter doctor --android-licenses
                    Press y for all.
                ****

                C:\Users\kccvi>flutter doctor
                    Building flutter tool...
                    Running pub upgrade...
                    Resolving dependencies... (6.8s)
                    Downloading packages... (1:24.2s)
                    Got dependencies.
                    Doctor summary (to see all details, run flutter doctor -v):
                    [√] Flutter (Channel stable, 3.41.2, on Microsoft Windows [Version 10.0.26100.7840], locale en-IN)
                    [√] Windows Version (Windows 11 or higher, 24H2, 2009)
                    [√] Android toolchain - develop for Android devices (Android SDK version 36.1.0)
                    [√] Chrome - develop for the web
                    [√] Visual Studio - develop Windows apps (Visual Studio Build Tools 2019 16.11.47)
                    [√] Connected device (3 available)
                    [√] Network resources

                    • No issues found!

    You should see:
        Flutter
        Android toolchain
        VSCode

STEP 3: Create Flutter Project in VS Code
    Recommended
        Open VSCode
        Open Terminal inside VSCode
            Ctr + `
        Navigate to folder you want project
            cd myprojects
        
        Create Project:
            flutter create myfirstapp

        Go inside project
            cd myfirstapp

        Open project in vscode
            code .

        project is ready.

STEP 4: Project Structure
    lib/
        main.dart  [ Entry point ]
    
    android/  [ Anroid Project]
    iOS/   [ iOS project ]
    pubspec.yaml  [ Dependencies ]

STEP 5: Modify Hello World
    lib/main.dart
        import 'package:flutter/material.dart';
        void main() {
        runApp(MyApp());
        }
        class MyApp extends StatelessWidget{

            Widget build(BuildContext context){
                return MaterialApp(
                    home: Scaffold(
                        appBar: AppBar(title: Text("My First App")),  
                            body: Center(
                                child: Text(
                                    "Hello World",
                                    style: TextStyle(fontSize:26),
                                ),
                            ),    
                        ),
                    );
                }
        }



        Now Run:

        PS C:\vat\SW\CO\Flutter-Project\S1-Installation\projects\myfirstapp> flutter run
            Connected devices:
            Windows (desktop) • windows • windows-x64    • Microsoft Windows [Version 10.0.26100.7840]
            Chrome (web)      • chrome  • web-javascript • Google Chrome 145.0.7632.110
            Edge (web)        • edge    • web-javascript • Microsoft Edge 145.0.3800.70
            [1]: Windows (windows)
            [2]: Chrome (chrome)
            [3]: Edge (edge)
            Please choose one (or "q" to quit): 2
            Launching lib\main.dart on Chrome in debug mode...
            Waiting for connection from debug service on Chrome...             53.2s

            Flutter run key commands.
            r Hot reload. 
            R Hot restart.
            h List all available interactive commands.
            d Detach (terminate "flutter run" but leave application running).
            c Clear the screen
            q Quit (terminate the application on the device).

            Debug service listening on ws://127.0.0.1:51883/7wPkxpadAK8=/ws
            A Dart VM Service on Chrome is available at: http://127.0.0.1:51883/7wPkxpadAK8=
            The Flutter DevTools debugger and profiler on Chrome is available at:
            http://127.0.0.1:51883/7wPkxpadAK8=/devtools/?uri=ws://127.0.0.1:51883/7wPkxpadAK8=/ws
            Starting application from main method in: org-dartlang-app:/web_entrypoint.dart.

    It will run on browser - Check Browser

    