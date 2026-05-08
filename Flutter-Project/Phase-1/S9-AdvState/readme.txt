Advanced State Management

Learning Objectives
    Understand limitations of setState and basic Provider
    Learn why advanced state management is needed
    Understand BLoC architecture
    Understand Riverpod basics
    Implement API loading state
    Implement error handling state

Part 1
    In previous session, we learned about setState and Provider
    They work well for small apps.

    But when applications grow large — with many screens, APIs, authentication and complete logic
    we need better architecture.

    That is where advanced state management tools like:
        • Riverpod
        • BLoC
        • Redux
        • GetX

Part 2 - Problem with setState
    Example problem:

    Imagine an e-commerce app.

    Screens:
        Product List
        Product Details
        Cart
        Wishlist
        Profile
        Orders

    Each screen needs shared data.
    Using only setState() becomes messy

    Problems:
        Hard to manage
        Hard to debug
        UI and business logic mixed
        Difficult to test

PART 3 – What is State Management Architecture?

    Large apps separate:
        UI Layer
        Business Logic
        Data Layer

    Example flow:
        API → Business Logic → State → UI        

    This separation improves: maintainability, testing, scalability

PART 4 – Introduction to BLoC

    BLoC = Business Logic Component
    UI should not contain business logic.

    UI -> Event -> BLoC -> State -> UI

    BLoC Architecture Flow
        User Action
            ↓
        Event
            ↓
        BLoC Logic
            ↓
        New State
            ↓
        UI Updates

    Example:
        User clicks Load Products

            Event: LoadProducts
                ↓
            BLoC calls API
                ↓
            State: Loading
                ↓
            State: Success
                ↓
            UI shows products

PART 5 – State Types in Real Apps
    Most apps use three main states.
        Loading State
        Success State
        Error State

    Example:
        Loading → show progress indicator
        Success → show data
        Error → show error message            

Practical - Hands On
    API Loading State Example
    We will simulate loading data from API.     

    States:
        Loading
        Data Loaded
        Error


Step 1 – Create State Enum
    enum ApiState {
        loading,
        success,
        error
    }


Step 2 – Create Provider for API State

    Create file:

        api_provider.dart
            import 'package:flutter/material.dart';

            enum ApiState {
                loading,
                success,
                error
            }

            class ApiProvider extends ChangeNotifier {
              ApiState state = ApiState.loading;
              
              String data = "";

                Future<void> fetchData() async {
                    state = ApiState.loading;
                    notifyListeners();                

                 await Future.delayed(Duration(seconds: 2));

                 try {
                        data = "Products Loaded Successfully";
                        state = ApiState.success;
                    } catch (e) {
                        state = ApiState.error;
                    }
                 notifyListeners();
            }
            }

        Step 3 – Register Provider

        Inside main.dart

        ChangeNotifierProvider(
            create: (_) => ApiProvider(),
            child: MyApp(),
        )

Step 4 – Build UI with State Handling
    import 'package:flutter/material.dart';
    import 'package:provider/provider.dart';
    import 'api_provider.dart';

    class ApiScreen extends StatelessWidget {

        @override
        Widget build(BuildContext context) {
            var api = Provider.of<ApiProvider>(context);
            return Scaffold(
                appBar: AppBar(
                    title: Text("API State Example"),
                ),

                body: Center(

                    child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                        if (api.state == ApiState.loading)
                            CircularProgressIndicator(),

                        if (api.state == ApiState.success)
                            Text(api.data, style: TextStyle(fontSize: 20)),

                        if (api.state == ApiState.error)
                            Text("Error loading data"),

                        SizedBox(height: 20),

                        ElevatedButton(

                        child: Text("Load Data"),
                            onPressed: () {
                                api.fetchData();
                            },
                        )

                    ],
                    ),
                ),

                );

            }

            }

App Behavior

    When button clicked:

        User clicks Load Data
            ↓
        Provider state = loading
            ↓
        UI shows progress indicator
            ↓
        API response arrives
            ↓
        State = success
            ↓
        UI shows data            

flutter_api_state_app
│
├── lib
│   ├── main.dart
│   ├── api_provider.dart
│   └── api_screen.dart        


flutter create flutter_api_state_app
cd flutter_api_state_app

Add Dependencies
pubspec.yaml
    dependencies:
    flutter:
        sdk: flutter

    provider: ^6.0.5
    http: ^1.1.0

Run:
  flutter pub get

lib/api_provider.dart  
    import 'dart:convert';
    import 'package:flutter/material.dart';
    import 'package:http/http.dart' as http;

    //Defines 3 states
    enum ApiState {
        loading,
        success,
        error
    }

    class ApiProvider extends ChangeNotifier {

        ApiState state = ApiState.loading;
        // Stores API data
        List posts = [];

        String errorMessage = "";

        // responsible for calling API
        /*
            fetchPosts()
            Responsible for calling API.
            Steps:
                1 → set loading state
                2 → call API
                3 → parse JSON
                4 → update state
                5 → notify UI
        */
        Future<void> fetchPosts() async {

            state = ApiState.loading;
            notifyListeners();

            try {

                final response = await http.get(
                    Uri.parse("https://jsonplaceholder.typicode.com/posts")
                );

                if (response.statusCode == 200) {
                    posts = json.decode(response.body);
                    state = ApiState.success;
                } else {
                    errorMessage = "Server Error";
                    state = ApiState.error;
                }

            } catch (e) {
                errorMessage = "Network Error";
                state = ApiState.error;
            }

            notifyListeners();
        }

    }

lib/api_screen.dart

    import 'package:flutter/material.dart';
    import 'package:provider/provider.dart';
    import 'api_provider.dart';

    class ApiScreen extends StatefulWidget {
        @override
        _ApiScreenState createState() => _ApiScreenState();
    }

    class _ApiScreenState extends State<ApiScreen> {

        // runs when screen loads
        @override
        void initState() {
            super.initState();
            // API call automatically executed.
            Future.microtask(() =>
             Provider.of<ApiProvider>(context, listen: false).fetchPosts()
            );
        }

                
        @override
        Widget build(BuildContext context) {

            var api = Provider.of<ApiProvider>(context);

            return Scaffold(

            appBar: AppBar(
                title: Text("API State Management"),
            ),

            body: Builder(
                builder: (context) {

                if (api.state == ApiState.loading) {

                    return Center(
                        child: CircularProgressIndicator(),
                    );

                }

                if (api.state == ApiState.error) {

                    return Center(
                    child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [

                        Text(api.errorMessage),

                        SizedBox(height: 20),

                        ElevatedButton(
                            onPressed: () {
                            api.fetchPosts();
                            },
                            child: Text("Retry"),
                        )

                        ],
                    ),
                    );

                }

                if (api.state == ApiState.success) {

                    return ListView.builder(
                        itemCount: api.posts.length,

                        itemBuilder: (context, index) {

                            var post = api.posts[index];

                            return ListTile(
                                title: Text(post["title"]),
                                subtitle: Text(post["body"]),
                            );

                        },
                    );

                }

                return Container();
                },
            ),

            );
        }
        }

main.dart
    import 'package:flutter/material.dart';
    import 'package:provider/provider.dart';
    import 'api_provider.dart';
    import 'api_screen.dart';

    void main() {

    runApp(

        ChangeNotifierProvider(
            create: (_) => ApiProvider(),
            child: MyApp(),
        ),

    );

    }

    class MyApp extends StatelessWidget {

        @override
        Widget build(BuildContext context) {

            return MaterialApp(
                debugShowCheckedModeBanner: false,
                home: ApiScreen(),
            );

        }

    }        


How the App Works

    Flow:

        App Start
            ↓
        ApiScreen loads
            ↓
        fetchPosts() called
            ↓
        State = Loading
            ↓
        API Request
            ↓
        State = Success
            ↓
        UI shows posts

1 Loading State
    User sees progress indicator

2 Error Handling
    Shows message if API fails.

3 Clean Architecture Pattern
    UI Layer → api_screen
    State Layer → api_provider
    Data Layer → API        