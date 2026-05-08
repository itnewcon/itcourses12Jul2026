State Management in Flutter

Learning Objectives:
    Understand what state is
    Understand local vs global state
    Use setState()
    Use Provider package
    Build Cart App
    Update total price dynamically

In Flutter, UI changes when data changes

Part 1 - What is State ?
    Example:

    Cart items increase
    Counter increases
    Form input changes
    API data loads

    This changing data is called State


State = data that can change during runtime and affect UI.
    Example:

    Cart items
    Counter value
    User login status
    API response

PART 2 – Local State
    What is Local State ?

    State used inside one widget only.

    Example:  Counter in one screen.


    class CounterApp extends StatefulWidget {
        @override
        _CounterAppState createState() => _CounterAppState();
    }

    class _CounterAppState extends State<CounterApp> {

        int count = 0;

        void increase() {
            setState(() {
                count++;
            });
        }

        @override
        Widget build(BuildContext context) {

            return Scaffold(

            appBar: AppBar(title: Text("Counter")),
            body: Center(
                child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [

                        Text("Count: $count", style: TextStyle(fontSize: 24)),

                        ElevatedButton(
                            onPressed: increase,
                            child: Text("Increase"),
                        )

                    ],
                    ),
                ),
                );
            }
            }

            setState() tells Flutter:
            Data changed → rebuild UI
            Without setState → UI will not update


PART 3 – Global State
    What is Global State?
        State shared across multiple screens/widgets.
        Example:
            Shopping cart
            User login
            Theme settings
            App settings
        
        Example:
            Product screen → add item to cart
            Cart screen → show total

            Both screens need same state.

PART 4 – Provider            
    Provider helps manage global state easily.
    Advantages:
        Simple
        Official Flutter recommendation
        Clean code
        Efficient updates


Build Shopping Cart App

Step 1 – Add Provider Dependency

    Open:
    pubspec.yaml

    Add:
    provider: ^6.0.5

    Run:
    flutter pub get


Step 2 – Create Cart Model

Create file:

    cart_provider.dart
    import 'package:flutter/material.dart';

    class CartProvider extends ChangeNotifier {

        List<int> prices = [];

        void addItem(int price) {
            prices.add(price);
            notifyListeners();
        }

        int get totalPrice {
            int total = 0;

            for (var price in prices) {
                total += price;
            }

            return total;
        }
    }

    ChangeNotifier allows UI to listen to changes.
    notifyListeners() updates UI.

Step 3 – Register Provider

In main.dart

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'cart_provider.dart';
import 'home_screen.dart';

void main() {

  runApp(

    ChangeNotifierProvider(
      create: (_) => CartProvider(),
      child: MyApp(),
    ),

  );

}

class MyApp extends StatelessWidget {

  @override
  Widget build(BuildContext context) {

    return MaterialApp(
      home: HomeScreen(),
    );

  }

}


Step 4 – Create Product Screen

Create:

home_screen.dart
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'cart_provider.dart';

class HomeScreen extends StatelessWidget {

  @override
  Widget build(BuildContext context) {

    var cart = Provider.of<CartProvider>(context);

    return Scaffold(

      appBar: AppBar(
        title: Text("Shopping App"),
      ),

      body: Column(
        children: [

          ListTile(
            title: Text("Laptop"),
            trailing: ElevatedButton(
              child: Text("Add ₹60000"),
              onPressed: () {
                cart.addItem(60000);
              },
            ),
          ),

          ListTile(
            title: Text("Phone"),
            trailing: ElevatedButton(
              child: Text("Add ₹20000"),
              onPressed: () {
                cart.addItem(20000);
              },
            ),
          ),

          ListTile(
            title: Text("Headphones"),
            trailing: ElevatedButton(
              child: Text("Add ₹5000"),
              onPressed: () {
                cart.addItem(5000);
              },
            ),
          ),

          SizedBox(height: 30),

          Text(
            "Total: ₹${cart.totalPrice}",
            style: TextStyle(fontSize: 22),
          )

        ],
      ),

    );

  }

}


User clicks "Add Laptop"
        ↓
Provider updates cart
        ↓
notifyListeners()
        ↓
UI automatically updates
        ↓
Total price changes

Example:

Laptop added → Total ₹60000
Phone added → Total ₹80000
Headphones added → Total ₹85000

UI updates automatically.

PART 5 – Why Provider is Better than setState
setState	                Provider
Local state	                Global state
Small apps	                Large apps
Rebuild entire widget	    Rebuild only needed widgets


Practice Tasks
    Add Remove item button
    Show number of items in cart
    Create Cart Screen
    Show list of added products

Interview Question
    What is state in Flutter?
    What is setState()?
    Difference between local and global state?
    What is Provider?
    What does notifyListeners() do?

What we have studied ?
    Understand State
    Use setState()
    Implement Provider
    Build cart system
    Update UI dynamically

This prepares you for:
    API-based apps
    Complex state management