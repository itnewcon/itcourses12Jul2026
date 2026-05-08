Enterprise level e-commerece app
    this is real industry architecture.
    1. Firebase Authentication
    2. Firestore Orders
    3. Provider State Management
    4. Payment Integration (Razorpay - India Friendly)
    5. Scalable Structure


Step 1 - Add Dependencies
   dependencies:
        flutter:
            sdk: flutter

        http: ^1.1.0
        provider: ^6.0.5

        firebase_core: ^2.0.0
        firebase_auth: ^4.0.0
        cloud_firestore: ^4.0.0

        razorpay_flutter: ^1.3.5 

    Run:    flutter pub get

Step 2 - Firebase Setup
    Use Firebase
        Create project in Firebase Console
        Add Android app
        Download google-services.json
            android/app/

    Add Gradle
        adnroid/build.gradle
            classpath 'com.google.gms:google-services:4.3.15'

        android/app/build.gradle

        apply plugin: 'com.google.gms.google-services'            


STEP 3 – PROJECT STRUCTURE
    lib/
    ├── main.dart
    ├── models/
    ├── services/
    │    ├── api_service.dart
    │    ├── auth_service.dart
    │    ├── firestore_service.dart
    │    └── payment_service.dart
    ├── providers/
    ├── screens/
    │    ├── login_screen.dart
    │    ├── product_screen.dart
    │    ├── cart_screen.dart
    │    └── checkout_screen.dart


    main.dart
        import 'package:flutter/material.dart';
        import 'package:provider/provider.dart';
        import 'package:firebase_core/firebase_core.dart';

        import 'providers/cart_provider.dart';
        import 'screens/login_screen.dart';

        void main() async {
            WidgetsFlutterBinding.ensureInitialized();
            await Firebase.initializeApp();

            runApp(MyApp());
        }

        class MyApp extends StatelessWidget {
        @override
        Widget build(BuildContext context) {
            return MultiProvider(
            providers: [
                ChangeNotifierProvider(create: (_) => CartProvider()),
            ],
            child: MaterialApp(
                debugShowCheckedModeBanner: false,
                home: LoginScreen(),
            ),
            );
        }
        }


    services/auth_service.dart
        import 'package:firebase_auth/firebase_auth.dart';

        class AuthService {
            final _auth = FirebaseAuth.instance;

            Future<User?> login(String email, String password) async {
                var res = await _auth.signInWithEmailAndPassword(
                    email: email, password: password);
                return res.user;
            }

            Future<User?> signup(String email, String password) async {
                var res = await _auth.createUserWithEmailAndPassword(
                    email: email, password: password);
                return res.user;
            }

            void logout() {
                _auth.signOut();
            }
        }        

    FIRESTORE SERVICE
        services/firestore_service.dart
            import 'package:cloud_firestore/cloud_firestore.dart';

            class FirestoreService {
                final db = FirebaseFirestore.instance;

                Future<void> saveOrder(String userId, List items, double total) async {
                    await db.collection('orders').add({
                        'userId': userId,
                        'items': items.map((e) => e.title).toList(),
                        'total': total,
                        'createdAt': DateTime.now(),
                    });
            }
        }        


    PAYEMENT SERVICE
        services/payment_service.dart
        import 'package:razorpay_flutter/razorpay_flutter.dart';

        class PaymentService {
            late Razorpay _razorpay;

            void init(
                Function success, Function error, Function externalWallet) {
                _razorpay = Razorpay();

                _razorpay.on(Razorpay.EVENT_PAYMENT_SUCCESS, success);
                _razorpay.on(Razorpay.EVENT_PAYMENT_ERROR, error);
                _razorpay.on(Razorpay.EVENT_EXTERNAL_WALLET, externalWallet);
            }

            void startPayment(double amount) {
                var options = {
                    'key': 'rzp_test_123456', // Replace with real key
                    'amount': (amount * 100).toInt(),
                    'name': 'Ecommerce App',
                    'description': 'Order Payment'
                };

                _razorpay.open(options);
            }

            void dispose() {
                _razorpay.clear();
            }
        }    


LoginScreen
    screens/login_screen.dart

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

        void login() async {
            var user = await AuthService().login(
                email.text,
                pass.text,
            );

            if (user != null) {
                Navigator.pushReplacement(
                    context,
                    MaterialPageRoute(builder: (_) => ProductScreen()),
                );
            }
        }

    @override
    Widget build(BuildContext context) {

        return Scaffold(
        appBar: AppBar(title: Text("Login")),

        body: Padding(
            padding: EdgeInsets.all(20),
            child: Column(
                children: [

                    TextField(controller: email),
                    TextField(controller: pass, obscureText: true),

                    ElevatedButton(
                        onPressed: login,
                        child: Text("Login"),
                    ),

                ],
            ),
        ),
        );
    }
    }



    screens/checkout_screen.dart
        import 'package:flutter/material.dart';
        import 'package:provider/provider.dart';

        import '../providers/cart_provider.dart';
        import '../services/payment_service.dart';
        import '../services/firestore_service.dart';
        import 'package:firebase_auth/firebase_auth.dart';

        class CheckoutScreen extends StatefulWidget {
        @override
        _CheckoutScreenState createState() => _CheckoutScreenState();
        }

        class _CheckoutScreenState extends State<CheckoutScreen> {

        late PaymentService payment;

        @override
        void initState() {
            super.initState();

            payment = PaymentService();

            payment.init(
            handleSuccess,
            handleError,
            handleExternal,
            );
        }

        void handleSuccess(response) async {

            var cart = Provider.of<CartProvider>(context, listen: false);
            var user = FirebaseAuth.instance.currentUser;

            await FirestoreService().saveOrder(
            user!.uid,
            cart.items,
            cart.total,
            );

            ScaffoldMessenger.of(context)
                .showSnackBar(SnackBar(content: Text("Payment Success")));
        }

        void handleError(response) {
            ScaffoldMessenger.of(context)
                .showSnackBar(SnackBar(content: Text("Payment Failed")));
        }

        void handleExternal(response) {}

        @override
        Widget build(BuildContext context) {

            var cart = Provider.of<CartProvider>(context);

            return Scaffold(
            appBar: AppBar(title: Text("Checkout")),

            body: Column(
                children: [

                Text("Total: ₹ ${cart.total}"),

                ElevatedButton(
                    onPressed: () {
                    payment.startPayment(cart.total);
                    },
                    child: Text("Pay Now"),
                )
                ],
            ),
            );
        }
        }    


            