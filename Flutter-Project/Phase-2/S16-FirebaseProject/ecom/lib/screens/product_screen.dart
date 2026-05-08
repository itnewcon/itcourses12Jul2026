import 'package:flutter/material.dart';
import '../models/product.dart';
import '../services/api_service.dart';
import '../core/cart.dart';
import 'cart_screen.dart';
import 'product_detail_screen.dart';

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
      appBar: AppBar(
        title: Text("Products"),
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
        ],
      ),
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
                      GestureDetector(
                        onTap: () {
                          Navigator.push(
                            context,
                            MaterialPageRoute(
                              builder: (_) =>
                                  ProductDetailScreen(product: product),
                            ),
                          );
                        },
                        child: Image.network(product.image, height: 100),
                      ),
                      Text(product.title, maxLines: 2),
                      Text("₹ ${product.price}"),
                      ElevatedButton(
                        onPressed: () {
                          Cart.add(product);
                          ScaffoldMessenger.of(context).showSnackBar(
                            SnackBar(content: Text("Added to Cart")),
                          );
                        },
                        child: Text("Add to Cart"),
                      ),
                    ],
                  ),
                );
              },
            ),
    );
  }
}