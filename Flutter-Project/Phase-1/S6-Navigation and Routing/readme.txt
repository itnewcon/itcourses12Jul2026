Navigation and Routing

All mobile app uses multiple screens, so understanding navigation is critical

Leaning Objectives:
    Understand navigation in Flutter
    Use Navigator.push() and Navigator.pop()
    Implement Named Routes
    Pass data between screens
    Build Login -> Home -> Profile flow

Part 1 - What is Navigation

    Every real mobile app has multiple screens.

    Flow:
        Login Screen
        ↓
        Home Screen
        ↓
        Profile Screen

        Moving from one screen to another is called Navigation.

    Flutter uses Navigator 
    Navigator works like a stack
                push           push
    Login Screen -> Home Screen ->  Profile Screen
                pop              pop

So:
    push() → open new screen
    pop() → go back


PART 2 – Navigator.push()
    Open New Screen
        Navigator.push(    // add new screen
            context,
            MaterialPageRoute(      // page transition
                builder: (context)=> HomeScreen(),   // builds new screen
            ),
        );


Screen 1 - Login Screen

    import 'package:flutter/material.dart';
    import 'home_screen.dart';

    class LoginScreen extends StatelessWidget {

        @override
        Widget build(BuildContext context) {
                return Scaffold(
                appBar: AppBar(title: Text("Login")),
                body: Center(
                        child: ElevatedButton(
                            child: Text("Login"),
                            onPressed: () {
                                Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                        builder: (context) => HomeScreen(),
                                    ),
                                );
                            },
                        ),
                    ),
                );

            }
    }

    Screen 2 - Home Screen
        import 'package:flutter/material.dart';

        class HomeScreen extends StatelessWidget {

            @override
            Widget build(BuildContext context) {

                return Scaffold(
                    appBar: AppBar(title: Text("Home")),

                    body: Center(
                        child: ElevatedButton(
                            child: Text("Go Back"),
                            onPressed: () {
                                Navigator.pop(context);
                            },
                        ),
                    ),
                );
            }
        }


Part 3 - Named Routes

    What are named routes

    Instead of writing navigation code everywhere, we define routes in one place.
        Example:
            /login
            /home
            /profile


    Define Routes
    Inside MaterialApp

    MaterialApp(
        initialRoute: '/login',
        routes:{
            '/login': (context) => LoginScreen(),
            '/home': (context) => HomeScreen(),
            '/profile': (context) => ProfileScreen()
        },
    )
    Navigate using route name
        Navigator.pushNamed(context, '/home');


Part 4 - Passing Data Between Screens
    Login -> send username to Home screen

    Login screen

    Navigator.push(context,
        MaterialPageRoute(
            builder: (context) => HomeScreen( username: "vishal" ),
        ),
    )

    Home Screen

    class HomeScreen extends StatelessWidget
    {
        final String username;

        HomeScreen({required this.username});

        @override
        Widget build(BuildContext context) {

            return Scaffold(
                appBar: AppBar(title: Text("Home")),
                body: Center(
                    child: Text("Welcome $username"),
                ),
            );
        }
    }


PRACTICAL PROJECT
    Login → Home → Profile Flow

    Step 1 – Login Screen
        import 'package:flutter/material.dart';
        import 'home_screen.dart';

        class LoginScreen extends StatelessWidget {

        final TextEditingController nameController = TextEditingController();

        @override
        Widget build(BuildContext context) {

            return Scaffold(
            appBar: AppBar(title: Text("Login")),

            body: Padding(
                padding: EdgeInsets.all(20),

                child: Column(
                children: [

                    TextField(
                        controller: nameController,
                        decoration: InputDecoration(
                            labelText: "Enter Name",
                        ),
                    ),

                    SizedBox(height: 20),

                    ElevatedButton(
                        child: Text("Login"),
                        onPressed: () {

                            Navigator.push(
                                context,
                                MaterialPageRoute(
                                    builder: (context) =>
                                        HomeScreen(username: nameController.text),
                                ),
                            );

                        },
                    )

                ],
                ),
            ),
            );
        }
        }


    Step 2 – Home Screen
        import 'package:flutter/material.dart';
        import 'profile_screen.dart';

        class HomeScreen extends StatelessWidget {

        final String username;

        HomeScreen({required this.username});

        @override
        Widget build(BuildContext context) {

            return Scaffold(

            appBar: AppBar(title: Text("Home")),

            body: Center(
                child: Column(

                mainAxisAlignment: MainAxisAlignment.center,

                children: [

                    Text(
                        "Welcome $username",
                        style: TextStyle(fontSize: 22),
                    ),

                    SizedBox(height: 20),

                    ElevatedButton(
                        child: Text("Go to Profile"),

                        onPressed: () {
                            Navigator.push(
                                context,
                                MaterialPageRoute(
                                    builder: (context) =>
                                        ProfileScreen(username: username),
                                ),
                            );

                        },
                    )

                ],
                ),
            ),
            );
        }
        }

    Step 3 – Profile Screen
        import 'package:flutter/material.dart';

        class ProfileScreen extends StatelessWidget {

        final String username;

        ProfileScreen({required this.username});

        @override
        Widget build(BuildContext context) {

            return Scaffold(

            appBar: AppBar(title: Text("Profile")),

            body: Center(
                child: Column(

                mainAxisAlignment: MainAxisAlignment.center,

                children: [

                    Text(
                        "User Profile",
                        style: TextStyle(fontSize: 24),
                    ),

                    SizedBox(height: 20),

                    Text(
                        "Name: $username",
                        style: TextStyle(fontSize: 18),
                    ),

                    //Assignment: Button Go Back

                ],
                ),
            ),

            );
        }
        }

Final App Flow
    Login Screen
        ↓
    Home Screen
        ↓
    Profile Screen

    User data flows through screens.

PRACTICE TASKS
    1. Create navigation:
        Home → Product List → Product Details
    2. Pass product data to details screen.
    3. Add logout button returning to login.














