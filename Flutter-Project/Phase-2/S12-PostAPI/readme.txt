Post API - Login System

Learning Objectives
    Understand POST API
    Learn sending body data
    Understand headers
    Implement Login API call
    Handle Success and failure responses
    Build a real login flow UI

Part 1 
    Till now we fetched data using GET API
    But real apps require sending data to server
        Login
        Signup
        Payment
        Form submission

    Today we will learn how to send data using POST API

    API used (Login API)
        We will use:
            https://reqres.in/api/login
    
Part 2 - What is POST API
    POST API is used to send data to server

    Example:
        Email + Password -> Server -> Response

Part 3 - Sending Body Data
    JSON Body Example
        {
            "email": "abc@gmail.com",
            "password":"abc123#
        }

    In Flutter
        body: json.encode({
            "email":email,
            "password":password
        })

Part 4 - Headers
    What are Headers ?
        Headers provide extra information to server.

        Example:
            headers:{
                "Content-Type": "application/json"
            }
    
Build Login System
    Step 1 - Project Structure
        lib/
        ├── main.dart
        ├── login_screen.dart
        └── home_screen.dart

    Step 2 - Add Dependency
        in YAML
        http: ^1.1.0

        Run: flutter pub get

    Step 3 - Login Screen UI + API Call

        Create: login_screen.dart
            import 'dart:convert';
            import 'package:flutter/material.dart';
            import 'package:http/http.dart' as http;
            import 'home_screen.dart';

            class LoginScreen extends StatefulWidget{
                @override
                _LoginScreenState createState() => _LoginScreenState();
            }

            class _LoginScreenState extends State<LoginScreen> {
                final emailController = TextEditingController();
                final passwordController = TextEditingController();

                bool isLoading = false;
                String errorMessage = "";

                Future<void> loginUser() async {
                    setState((){
                        isLoading=true;
                        errorMessage="";
                    });

                    final response = await http.post(
                        Uri.parse("https://reqres.in/api/login"),
                        headers:{
                            "Content-Type":"application/json"
                        },

                        body: json.encode({
                            "email": emailController.text,
                            "password": passwordController.text
                        }),
                    );

                    setState((){
                        isLoading=false;
                    });

                    if(response.statusCode == 200)
                    {
                        final data = json.decode(response.body);
                        String token = data["token"];

                        Navigator.push(
                            context,
                            MaterialPageRoute(
                                builder: (context) => HomeScreen(token:token),
                            ),
                        );
                    }else{
                        setState((){
                            errorMessage="Login Failed";
                        });
                    }
                }

                @override
                Widget build(BuildContext context)
                {
                    return Scaffold(
                        appBar: AppBar(title: Text("Login")),
                        body: Padding(
                            padding: EdgeInsets.all(20),
                            child: Column(
                                children:[
                                    TextField(
                                        controller: emailController,
                                        decoration: InputDecoration(labelText: "Email"),
                                    ),
                                    SizedBox(height: 20),
                                    TextField(
                                        controller: passwordController,
                                        obscureText: true,
                                        decoration: InputDecoration(labelText: "Password"),
                                    ),

                                    SizedBox(height:20),

                                    if(errorMessage.isNotEmpty)
                                        Text(errorMessage, style: TextStyle(color: Colors.red)),
                                    SizedBox(height:20),

                                    isLoading
                                        ? CircularProgressIndicator()
                                        : ElevatedButton(
                                            onPressed: loginUser,
                                            child: Text("Login"),
                                        )
                                ],
                            ),
                        ),
                    );
                }
            }



Step 4 - Home Screen
    home_screen.dart

    import 'package:flutter/material.dart';

    class HomeScreen extends StatelessWidget {

    final String token;

    HomeScreen({required this.token});

    @override
    Widget build(BuildContext context) {

        return Scaffold(

        appBar: AppBar(title: Text("Home")),

        body: Center(
            child: Text(
            "Login Successful\nToken: $token",
            textAlign: TextAlign.center,
            ),
        ),

        );
    }
    }

Step 5 - main.dart
    import 'package:flutter/material.dart';
    import 'login_screen.dart';

    void main()
    {
        runApp(MyApp());
    }

    class MyApp extends StatelessWidget{
        @override
        Widget build(BuildContext context)
        {
            return MaterialApp(
                debugShowCheckedModeBanner: false,
                home: LoginScreen(),
            )
        }
    }

Part 5 - How Login Works
    User enters email and password
            ↓
    Post API request sent
            ↓
    Server validates user
            ↓
    Success -> token returned
            ↓
    Navigate to Home Screen


Success Case
    status: 200
    Response:
    {
        "token":"abc123"
    }

Failure Case
    status: 400
    Response:
        {
            "error":"user not found"
        }

    




PRACTICE TASKS
    Task 1
        Show API error message from response

    Task 2
        Add form validation
            ✔ Email required
            ✔ Password required

    Task 3
        Disable button while loading

    Task 4
        Store token in variable and display

    Task 5
        Add Logout button









