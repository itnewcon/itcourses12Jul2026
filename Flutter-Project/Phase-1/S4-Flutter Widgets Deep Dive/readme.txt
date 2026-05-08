Flutter Widgets Deep Dive
Today is very important:
Now we move from Dart → into real Flutter development.

Everything in Flutter is a Widget.

Learning Objectives:
    What is a Widget
    Types of Widgets
    Stateless vs Stateful
    Core layout widgets
    Basic UI structure
    How widgets combine to build screen


PART 1 – What is a Widget?
    Everything is a Widget.

    Text is a widget.
    Button is a widget.
    Screen is a widget.
    Even the whole app is a widget

    A widget is a building block of UI.

    In Flutter:
        UI = combination of widgets
        Widgets are nested inside each other    

PART 2 – Types of Widgets

Flutter mainly has two types:
    StatelessWidget
    StatefulWidget

PART 3 – Stateless Widget
    What is StatelessWidget?
        A widget that does not change after creation.

    Example:
        Text
        Icon
        Static screen    

    Example:
        import 'package:flutter/material.dart';

        void main()
        {
            runApp(MyApp());    // runApp() → starts app
        }

        class MyApp extends StatelessWidget
        {
            @override
            Widget build(BuildContext context)
            {
                return MaterialApp(     // MaterialApp → main app wrapper
                    home: Scaffold(     // Scaffold → basic page structure
                        body: Center(   // Center → centers widget
                            child: Text("Hello Flutter"),   // Text → displays text
                        ),
                    ),
                );
            }
        }


PART 4 – Stateful Widget
    What is StatefulWidget?
        A widget that can change during runtime.
        Example:
            Counter
            Form
            Cart
            Toggle button


class CounterApp extends StatefulWidget {
    @override
    _CounterAppState craeteState() => _CounterAppState();

}

class _CounterAppState extends State<CounterApp>{
    int count=0;

    void increment(){   // Without setState → UI won’t update.
        setState(       // setState() → tells Flutter to rebuild UI.
            (){count++}
        );
    }

    @override
    Widget build(BuildContext context)
    {
        return Scaffold(
            body: Center(
                child: Column(
                    mainAxisAlignment = MainAxisAlignment.center,
                    children: [
                        Text("Count:$count"),
                        ElevatedButton(
                            onPressed: increment,
                            child: Text("Increase")
                        ),
                    ],
                ),
            ),
        );
    }

}


PART 5 – Core Layout Widgets
    Container
        Used for:
            Height
            Width
            Color
            Padding
            Decoration

        Example:
            Container(
                height: 100,
                width: 100,
                color: Colors.blue,
            )

    Row
        Arrange widgets horizontally.
        Row(
            children: [
                Icon(Icons.star),
                Text("Rating")
            ],
        )            


    Column
        Arrange widgets vertically.

        Column(
            children: [
                Text("Name"),
                Text("Age"),
            ],
        )

    SizedBox
        Used for spacing.
        SizedBox(height: 20)

    Padding
        Padding(
            padding: EdgeInsets.all(16),
            child: Text("Hello"),
        )

    Expanded
        Used inside Row/Column to take remaining space.

        Row(
            children: [
                Expanded(child: Container(color: Colors.red)),
                Expanded(child: Container(color: Colors.green)),
            ],
        )            