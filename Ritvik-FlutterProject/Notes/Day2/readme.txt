Everything in Flutter is a Widget

Yes, literally everything you see on the screen—a button, text, image, layout, 
even spacing—is a widget

we'll understand widgets and start building our first real Flutter 
user interface.

Learning Objectives

    "By the end of today's session, you will be able to:
        Understand what widgets are
        Differentiate between Stateless and Stateful widgets
        Build UI using Text, Container, Row, and Column
        Create your first custom screen"


What are widgets ?
    A widget is simply a building block of a Flutter application

    Text
    Button
    Image
    Container
    Row
    Column

    Everything is made from widgets.

    First Widget Example
        This simple widget displays text on the screen.

        Text(
            'Hello Flutter!',
        )

Stateless vs Stateful Widgets

    Stateless Widget
        "A Stateless Widget never changes after it is created.
        It displays static information."

        Examples:
            Logo
            Heading
            Static text
            Icons

    class MyWidget extends StatelessWidget{

        @override
        Widget build(BuildContext context)
        {
            return Text("Welcome");
        }
    }


Stateful Widget

    "A Stateful Widget can change during runtime.

    It is used when the UI needs to update."

    Examples:

        Counter
        Form
        Checkbox
        Toggle button
        
        class MyWidget extends StatefulWidget {
            @override
            _MyWidgetState createState() => _MyWidgetState();
        }    

    Stateless = Printed photograph
    Stateful = Live video stream

    A photo never changes.

    A video keeps updating.


Hands-On Project: Basic UI


    import 'package:flutter/material.dart';

    void main() {
        runApp( MyApp() );
    }

    class MyApp extends StatelessWidget {
    @override
    Widget build(BuildContext context) {
        return MaterialApp(
        home: Scaffold(
                appBar: AppBar(
                    title: Text('Widgets Demo'),
                ),
                body: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                        Text(
                            'Welcome to Flutter',
                            style: TextStyle(
                                fontSize: 28,
                                fontWeight: FontWeight.bold,
                            ),
                        ),

                        SizedBox(height: 20),

                        Container(
                            width: 200,
                            height: 100,
                            color: Colors.blue,
                            child: Center(
                                    child: Text(
                                            'Container Widget',
                                            style: TextStyle(
                                                color: Colors.white,
                                            ),
                                ),
                            ),
                        ),

                        SizedBox(height: 30),

                        Row(
                            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                            children: [
                                Icon(Icons.home, size: 40),
                                Icon(Icons.favorite, size: 40),
                                Icon(Icons.settings, size: 40),
                            ],
                        ),
                    ],
                ),
        ),
        );
    }
    }


Text Widget

"Used to display text."

Text('Welcome to Flutter')
Container Widget

"A box widget used for styling, spacing, and decoration."

Container(
  width: 200,
  height: 100,
  color: Colors.blue,
)
Column Widget

"Arranges widgets vertically."

Column(
  children: []
)
Row Widget

"Arranges widgets horizontally."

Row(
  children: []
)



Create your own profile card using:
    Text
    Container
    Row
    Column

    Suggested fields:
        Name
        Role
        Contact icons


import 'package:flutter/material.dart';

void main() {
  runApp(const BusinessCardApp());
}

class BusinessCardApp extends StatelessWidget {
  const BusinessCardApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Business Card',
      theme: ThemeData(
        primarySwatch: Colors.blue,
      ),
      home: const BusinessCardScreen(),
    );
  }
}

class BusinessCardScreen extends StatelessWidget {
  const BusinessCardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade200,
      body: Center(
        child: Container(
          width: 350,
          padding: const EdgeInsets.all(25),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(25),
            boxShadow: [
              BoxShadow(
                blurRadius: 15,
                spreadRadius: 3,
                color: Colors.black.withValues(alpha: 0.15),
                offset: const Offset(0, 8),
              ),
            ],
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              const CircleAvatar(
                radius: 50,
                backgroundColor: Colors.blue,
                child: Icon(
                  Icons.person,
                  size: 60,
                  color: Colors.white,
                ),
              ),

              const SizedBox(height: 20),

              const Text(
                'Yuvan Teli',
                style: TextStyle(
                  fontSize: 28,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 8),

              Text(
                'Flutter Developer',
                style: TextStyle(
                  fontSize: 18,
                  color: Colors.grey.shade700,
                  letterSpacing: 1,
                ),
              ),

              const SizedBox(height: 25),

              Divider(color: Colors.grey.shade300),

              const SizedBox(height: 20),

              Row(
                mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                children: const [
                  Icon(
                    Icons.facebook,
                    color: Colors.blue,
                    size: 35,
                  ),
                  Icon(
                    Icons.camera_alt,
                    color: Colors.purple,
                    size: 35,
                  ),
                  Icon(
                    Icons.alternate_email,
                    color: Colors.lightBlue,
                    size: 35,
                  ),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }
}        