Introduction to Flutter & Mobile Development

Learning Objectives
    Understand what mobile application development is
    Differentiate between Native and Cross-Platform development
    Understand what Flutter is and why it is used
    Know basic Flutter architecture and key components
    Understand real-world career relevance of Flutter
    Successfully set up Flutter development environment (overview level)
    Run their first Flutter application (demo overview)

In this session, we will understand:
    What mobile app development means
    Why Flutter is created
    How Flutter is changing the industry
    And how developers build real applications using Flutter

What is Mobile Application Development?

Mobile Application Development is the process of creating software applications 
that run on mobile devices like:
    Android phones
    iPhones
    Tablets

    These applications can be:
        WhatsApp (Messaging App)
        Amazon (E-commerce App)
        Uber (Ride Booking App)
        Instagram (Social Media App)

    Mobile apps are programs that run inside your phone and help you perform tasks like chatting, shopping, 
    booking rides, learning, and entertainment.


Types of Mobile App Development
    1. Native App Development
       Native apps are built separately for each platform:
            Android → Java / Kotlin
            iOS → Swift / Objective-C


        Advantages:
            High performance
            Full access to device features

        Disadvantages:
            Two separate codebases
            Expensive development
            More maintenance    

    2. Web Apps (Mobile Web)

        These are websites that behave like apps.

        Example:
            amazon.com mobile version
            m.facebook.com


        Advantages:
            Easy to develop
            No installation needed
        Disadvantages:
            Poor performance compared to apps
            Limited device access

    3. Cross-Platform Development (Flutter comes here)
       This is the modern approach.
       You write one codebase, and it runs on:
            Android
            iOS
            Web
            Desktop             

        Advantages:
            One code for all platforms
            Faster development
            Cost-effective
            High performance


        This is why companies are moving to Flutter.


SECTION 3: What is Flutter?
    Flutter is an open-source UI toolkit developed by Google.
        It is used to build:
            Mobile apps (Android + iOS)
            Web apps
            Desktop applications

        All using a single programming language called Dart.
        Flutter = UI Framework + Tools + Widgets + Rendering Engine


SECTION 4: Why Flutter is So Popular?
    One codebase for multiple platforms
    Fast development using Hot Reload
    Beautiful UI using widgets
    High performance (near-native)
    Backed by Google
    Huge community support
    Startup-friendly and cost-saving    


SECTION 5: Flutter Architecture
    Flutter has 3 main layers:

        1. Framework Layer (Dart)
        Widgets
        UI components
        Business logic

        This is what developers write.

        2. Engine Layer (C++)
        Rendering system
        Graphics engine (Skia)

        3. Embedder Layer
        Connects Flutter with Android/iOS
        Makes app run on device.

        Flutter is like a restaurant:
        Framework = Chef (you write recipes)
        Engine = Kitchen (prepares food)
        Embedder = Delivery system (brings food to customer)

Section 8 : environment setup
    To start Flutter development:
        Install Flutter SDK
        Set environment variable PATH
        Install VS Code
        Install Flutter & Dart extensions
        Install Android Studio
        Setup emulator
        Run command: flutter doctor

In VSCode
Open Terminal

Step 1:
    We create a project using:
    Run: flutter create my_app

Step 2: File -> Open -> select project my_app
    Open in VS Code
    
Step 3:
    Run app: flutter run

