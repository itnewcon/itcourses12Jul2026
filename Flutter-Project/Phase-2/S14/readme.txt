Firebase Integration

Learning Objectives:
    Understand Firebase
    Setup Firebase in Flutter
    Implement Authentication (Login/Signup)
    Use Cloud Firestore database
    Work with real-time data updates


Till now, we used APIs to fetch data.
But in real-world apps, we need:
    Authentication
    Database
    Real-time updates
    Backend services

Instead of building backend from scratch, we use Firebase

Part 2 - What is Firebase
    Firebase is a Backend-as-a-Service (BaaS)

    It provides:
        Authentication
        Firestore Database
        Hosting
        Push Notifications
        Analytics

PART 3 – Firebase Setup
    Step 1 - Go to Firebase Console
        Open: https://console.firebase.google.com


    Step 2 - Create Project
        Click Add Project
        Enter project name
        Disable Google Analytics (optional)

    Step 3 - Add Android App
        Click Android icon
        Enter package name
        com.example.myapp
        (Find in android/app/src/main/AndroidManifest.xml)

    Step 4 – Download google-services.json
        Download file
            android/app/ 

    Step 5 - Configure Gradle
        android/build.gradle

        Add: classpath 'com.google.gms:google-services:4.3.15'

        Open: android/app/build.gradle
        Add: apply plugin: 'com.google.gms.google-services'

    
    Step 6 - Add Fluter Dependencies
        Open: pubspec.yaml
        Add:
            firebase_core: ^2.0.0
            firebase_auth: ^4.0.0
            cloud_firestore: ^4.0.0

        Run:
            flutter pub get

        