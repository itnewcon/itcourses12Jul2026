Flutter App
    Product List (API)
    Product Details
    Add to Cart
    Cart Screen
    Checkout 
    Login System
    Clean UI
    Firebase backend


Create Project
    flutter create ecommerce_app
    cd ecommerce_app
    code .

    flutter run -d chrome

    
Step 2 - Project Structure
    lib/
    ├── main.dart
    ├── core/
    ├── models/
    ├── services/
    ├── screens/
    ├── widgets/

Step 3 - Plan App Screens
    We will build:
        1. Login Screen
        2. Product List Screen
        3. Product Detail Screen
        4. Cart Screen
        5. Checkout Screen    

Step 4 - Use Product API
    We will use:
        https://fakestoreapi.com/products        

open pubspec.yaml
    Add
        dependencies:
            flutter:
                sdk: flutter
            http: ^0.13.6
STEP 5 – Create Product Model
    lib/models/product.dart

    class Product {
    final int id;
    final String title;
    final double price;
    final String image;
    final String description;

    Product({
        required this.id,
        required this.title,
        required this.price,
        required this.image,
        required this.description,
    });

    factory Product.fromJson(Map<String, dynamic> json) {
        return Product(
        id: json['id'],
        title: json['title'],
        price: json['price'].toDouble(),
        image: json['image'],
        description: json['description'],
        );
    }
    }



STEP 6 – API Service

    lib/services/api_service.dart

    import 'dart:convert';
    import 'package:http/http.dart' as http;
    import '../models/product.dart';

    class ApiService {

    Future<List<Product>> fetchProducts() async {

        final response = await http.get(
        Uri.parse("https://fakestoreapi.com/products")
        );

        if (response.statusCode == 200) {

        List data = json.decode(response.body);

        return data.map((e) => Product.fromJson(e)).toList();

        } else {
        throw Exception("Failed to load products");
        }
    }

    }



STEP 7 – Product List Screen

    lib/screens/product_screen.dart

    import 'package:flutter/material.dart';
    import '../models/product.dart';
    import '../services/api_service.dart';

    class ProductScreen extends StatefulWidget {
    @override
    _ProductScreenState createState() => _ProductScreenState();
    }

    class _ProductScreenState extends State<ProductScreen> {

    List<Product> products = [];
    bool isLoading = true;

    @override
    void initState() {
        super.initState();
        loadProducts();
    }

    void loadProducts() async {
        products = await ApiService().fetchProducts();

        setState(() {
        isLoading = false;
        });
    }

    @override
    Widget build(BuildContext context) {

        return Scaffold(

        appBar: AppBar(title: Text("Products")),

        body: isLoading
            ? Center(child: CircularProgressIndicator())
            : GridView.builder(

                gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
                    crossAxisCount: 2,
                ),

                itemCount: products.length,

                itemBuilder: (context, index) {

                    final product = products[index];

                    return Card(
                    child: Column(
                        children: [

                        Image.network(product.image, height: 100),

                        Text(product.title, maxLines: 2),

                        Text("₹ ${product.price}"),

                        ],
                    ),
                    );

                },
                ),
        );
    }
    }


STEP 8 – Add to Cart (Basic)

Create simple cart list:

lib/core/cart.dart

import '../models/product.dart';

class Cart {
  static List<Product> items = [];

  static void add(Product product) {
    items.add(product);
  }

  static void remove(Product product) {
    items.remove(product);
  }
}

STEP 9 – Add Button in Product UI

Inside GridView item:

ElevatedButton(
  onPressed: () {
    Cart.add(product);

    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text("Added to Cart")),
    );
  },
  child: Text("Add to Cart"),
)


STEP 10 – Cart Screen


lib/screens/cart_screen.dart

import 'package:flutter/material.dart';
import '../core/cart.dart';

class CartScreen extends StatelessWidget {

  @override
  Widget build(BuildContext context) {

    return Scaffold(

      appBar: AppBar(title: Text("Cart")),

      body: ListView.builder(
        itemCount: Cart.items.length,

        itemBuilder: (context, index) {

          final item = Cart.items[index];

          return ListTile(
            title: Text(item.title),
            subtitle: Text("₹ ${item.price}"),
          );

        },
      ),
    );
  }
}

STEP 11 – Navigation

Add button in ProductScreen AppBar:

actions: [
  IconButton(
    icon: Icon(Icons.shopping_cart),
    onPressed: () {
      Navigator.push(
        context,
        MaterialPageRoute(builder: (_) => CartScreen()),
      );
    },
  )
]