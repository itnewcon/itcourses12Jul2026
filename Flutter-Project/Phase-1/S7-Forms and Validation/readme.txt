Forms and Validation in Flutter

Learning Objectives
    Understand TextEditingController
    Understand Form Widget
    Use TextFormField
    Implement input validation
    Build Login Form
    Build Signup Form

Why Forms are important

    Almost every application requires user input.

    Examples:
        Login Form
        Signup Form
        Profile Update Form
        Payment Form

    To handle user input properly we use Forms in Flutter.


TextEditingController
    What is TextEditingController ?
        It is used to read text from TextField

    User enter email -> controller reads value

    TextEditingController eC = TextEditingController();

    Use in TextField
        TextField(
            controller: eC,
        )

    Get Value:
        String email = eC.text;



Example:
    import 'package:flutter/material.dart';

    class InputExample extends StatelessWidget {

        final TextEditingController nC = TextEditingController();

            @override
            Widget build(BuildContext context) {

                return Scaffold(
                        appBar: AppBar(title: Text("Input Example")),
                        body: Padding(
                            padding: EdgeInsets.all(30),
                            child: Column(
                                children:[
                                    TextField(
                                        controller: nC,
                                        decoration: InputDecoration(labelText: "Enter Name",),
                                    ),

                                    SizedBox(height: 20),

                                    ElevatedButton(
                                        child: Text("Show Name"),
                                        onPressed:(){
                                            print(nC.text);
                                        }
                                    )
                                ],
                            ),
                        ),
                );
            }
    }
Why Form Widget?
    Helps to:
        Validate inputs
        Manage multiple fields
        Submit data properly

    Structure of Form
        Form(
            key: _formKey,
            child: Column(
                children: [
                    TextFormField(),
                    TextFormField(),
                ],
            )
        )


Form Validation
    What is Validation ?

    Validation ensures user enters correct data

    Examples:
        Email must be valid
        Password must be 6+ characters
    
    Add Validation
        TextFormField(
            validator: (value){
                if(value == null || value.isEmpty )
                {
                    return "Field can not be empty";
                }
                return null;
            },
        )

    Validate Form
        if(_formKey.currentState!.validate())
        {
            print("Form Valid");
        }


Build Login Form

Step 1 - Create Form Key
    final _formKey = GlobalKey<FormState>();

Step 2 - Login Screen
    import 'package:flutter/material.dart';

    class LoginForm extends StatefulWidget {
    @override
        _LoginFormState createState() => _LoginFormState();
    }

    class _LoginFormState extends State<LoginForm> {
        final _formKey = GlobalKey<FormState>();

        final emailController = TextEditingController();
        final passwordController = TextEditingController();

        @override
        Widget build(BuildContext context) {

            return Scaffold(

            appBar: AppBar(title: Text("Login")),

            body: Padding(
                padding: EdgeInsets.all(20),
                child: Form(
                    key: _formKey,
                    child: Column(
                        children:[
                            TextFormField(
                                controller: emailController,
                                decoration: InputDecoration(
                                    labelText: "Email",
                                ),

                                validator: (value) {
                                    if (value!.isEmpty) {
                                        return "Enter email";
                                    }
                                    return null;
                                },
                            ),

                             SizedBox(height: 20),

                            TextFormField(
                                controller: passwordController,
                                obscureText: true,

                                decoration: InputDecoration(
                                    labelText: "Password",
                                ),

                                validator: (value) {
                                    if (value!.length < 6) {
                                        return "Password must be 6 characters";
                                    }
                                    return null;
                                },
                            ),

                            SizedBox(height: 30),

                            ElevatedButton(

                                child: Text("Login"),

                                onPressed: () {
                                    if (_formKey.currentState!.validate()) {
                                        print(emailController.text);
                                        print(passwordController.text);
                                    }
                                },
                            )

                        ]
                    )
                )



PRACTICAL 2 – Build Signup Form
    Signup form fields:
        Name
        Email
        Password
        Confirm Password


import 'package:flutter/material.dart';

class SignupForm extends StatefulWidget {
  @override
  _SignupFormState createState() => _SignupFormState();
}

class _SignupFormState extends State<SignupForm> {

  final _formKey = GlobalKey<FormState>();

  final nameController = TextEditingController();
  final emailController = TextEditingController();
  final passwordController = TextEditingController();

  @override
  Widget build(BuildContext context) {

    return Scaffold(

      appBar: AppBar(title: Text("Signup")),

      body: Padding(
        padding: EdgeInsets.all(20),

        child: Form(

          key: _formKey,

          child: Column(
            children: [

              TextFormField(
                controller: nameController,
                decoration: InputDecoration(labelText: "Name"),

                validator: (value) {
                  if (value!.isEmpty) {
                    return "Enter name";
                  }
                  return null;
                },
              ),

              SizedBox(height: 20),

                TextFormField(
                controller: emailController,
                decoration: InputDecoration(labelText: "Email"),

                validator: (value) {
                  if (!value!.contains("@")) {
                    return "Enter valid email";
                  }
                  return null;
                },
              ),

            SizedBox(height: 20),

              TextFormField(
                controller: passwordController,
                obscureText: true,
                decoration: InputDecoration(labelText: "Password"),

                validator: (value) {
                  if (value!.length < 6) {
                    return "Password too short";
                  }
                  return null;
                },
              ),

                SizedBox(height: 30),

              ElevatedButton(
                child: Text("Signup"),

                onPressed: () {

                  if (_formKey.currentState!.validate()) {

                    print("Signup Success");

                  }

                },
              )

            ],
            ),
            ),
        ),
        );
    }
    }

Practice Tasks:
    Add confirm password field

        Check:
            password == confirmPassword

    Create registration form
    Fields:
        Name
        Phone
        Email
        Password    

    Add phone validation    





Email Validation
    if (!value.contains("@")) {
        return "Invalid email";
    }                

Password Validation
    if (value.length < 6) {
        return "Password must be 6 characters";
    }    

Empty Field Validation
    if (value.isEmpty) {
        return "Field required";
    }    




