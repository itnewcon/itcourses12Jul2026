Update Auth Service

lib/services/auth_service.dart

Replace FULL code:

import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';

class AuthService {

  final _auth = FirebaseAuth.instance;
  final _db = FirebaseFirestore.instance;

  // SIGNUP + SAVE TO FIRESTORE
  Future<User?> signup(String email, String password) async {

    try {

      var res = await _auth.createUserWithEmailAndPassword(
        email: email,
        password: password,
      );

      var user = res.user;

      // SAVE USER IN FIRESTORE
      await _db.collection('users').doc(user!.uid).set({
        'uid': user.uid,
        'email': email,
        'createdAt': DateTime.now(),
      });

      return user;

    } catch (e) {
      print("Signup Error: $e");
      return null;
    }
  }

  // LOGIN
  Future<User?> login(String email, String password) async {

    try {
      var res = await _auth.signInWithEmailAndPassword(
        email: email,
        password: password,
      );

      return res.user;

    } catch (e) {
      print("Login Error: $e");
      return null;
    }
  }

  void logout() {
    _auth.signOut();
  }
}




STEP 2 – UPDATE LOGIN SCREEN (ADD SIGNUP BUTTON)

lib/screens/login_screen.dart

Replace with this:

import 'package:flutter/material.dart';
import '../services/auth_service.dart';
import 'product_screen.dart';

class LoginScreen extends StatefulWidget {
  @override
  _LoginScreenState createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {

  final email = TextEditingController();
  final pass = TextEditingController();

  bool isLoading = false;

  void login() async {

    setState(() => isLoading = true);

    var user = await AuthService().login(
      email.text,
      pass.text,
    );

    setState(() => isLoading = false);

    if (user != null) {
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(builder: (_) => ProductScreen()),
      );
    } else {
      showMessage("Login Failed");
    }
  }

  void signup() async {

    setState(() => isLoading = true);

    var user = await AuthService().signup(
      email.text,
      pass.text,
    );

    setState(() => isLoading = false);

    if (user != null) {
      showMessage("Signup Success");
    } else {
      showMessage("Signup Failed");
    }
  }

  void showMessage(String msg) {
    ScaffoldMessenger.of(context)
        .showSnackBar(SnackBar(content: Text(msg)));
  }

  @override
  Widget build(BuildContext context) {

    return Scaffold(

      appBar: AppBar(title: Text("Login / Signup")),

      body: Padding(
        padding: EdgeInsets.all(20),
        child: Column(
          children: [

            TextField(
              controller: email,
              decoration: InputDecoration(labelText: "Email"),
            ),

            SizedBox(height: 20),

            TextField(
              controller: pass,
              obscureText: true,
              decoration: InputDecoration(labelText: "Password"),
            ),

            SizedBox(height: 20),

            isLoading
                ? CircularProgressIndicator()
                : Column(
                    children: [

                      ElevatedButton(
                        onPressed: login,
                        child: Text("Login"),
                      ),

                      ElevatedButton(
                        onPressed: signup,
                        child: Text("Signup"),
                      ),

                    ],
                  )

          ],
        ),
      ),
    );
  }
}