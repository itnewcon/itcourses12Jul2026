
Step 7 -Initialize Firebase
    update main.dart

    import 'package:flutter/material.dart';
    import 'package:firebase_core/firebase_core.dart';
    import 'login_screen.dart';

    void main() async{

        WidgetsFlutterBinding.ensureInitialized();
        await Firebase.initializeApp();
        runApp(MyApp());
    }

    class MyApp extends StatelessWeidget{

        @override
        Widget build(BuildContext context)
        {
            return MaterialApp(
                debugShowCheckedModeBanner: false,
                home: LoginScreen(),
            );
        }
    }


Part 4 - Firebase Authentication
    What is Authentication
        Allows users to :
            Sign up
            Login
            Logout

        
    Login/ Signup with Firebase


    Step 1 - Create Login Screen

        import 'package:flutter/material.dart';
        import 'package:firebase_auth/firebase_auth.dart';
        import 'home_screen.dart';

        class LoginScreen extends StatefulWidget{
            @override
            _LoginScreenState createState() => _LoginScreenState();
        }

        class _LoginScreenState extends State<LoginScreen>{
            final emailController = TextEditingController();
            final passwrodController = TextEditingController();

            Future<void> login() async {
                try{
                    await FirebaseAuth.instance.signInWithEmailAndPassword(
                        email: emailController.text,
                        password: passwrodController.text,
                    );

                    Navigator.push(
                        context,
                        MaterialPageRoute(builder:(_) => HomeScreen() ),
                    );
                }catch(e){
                    ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(context: Text("LoginFailed)),
                    );
                }
            }

          Future<void> signup() async {

                try {

                await FirebaseAuth.instance.createUserWithEmailAndPassword(
                    email: emailController.text,
                    password: passwordController.text,
                );

                ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(content: Text("Signup Successful")),
                );

                } catch (e) {

                    ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(content: Text("Signup Failed")),
                    );

                }
            }
            

            @override
            Widget build(BuildContext context) {

                return Scaffold(

                appBar: AppBar(title: Text("Firebase Auth")),

                body: Padding(
                    padding: EdgeInsets.all(20),

                    child: Column(
                    children: [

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

                        SizedBox(height: 20),

                        ElevatedButton(
                            onPressed: login,
                            child: Text("Login"),
                        ),

                        ElevatedButton(
                            onPressed: signup,
                            child: Text("Signup"),
                        ),

                    ],
                    ),
                ),
                );
            }
            }

