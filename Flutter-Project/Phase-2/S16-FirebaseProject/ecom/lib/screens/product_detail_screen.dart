import 'package:flutter/material.dart';
import '../models/product.dart';
import '../core/cart.dart';

class ProductDetailScreen extends StatelessWidget {
  final Product product;

  ProductDetailScreen({required this.product});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Details")),
      body: Padding(
        padding: EdgeInsets.all(16),
        child: Column(
          children: [
            Image.network(product.image, height: 200),
            SizedBox(height: 20),
            Text(product.title, style: TextStyle(fontSize: 18)),
            Text("₹ ${product.price}"),
            SizedBox(height: 20),
            Text(product.description),
            SizedBox(height: 20),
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
      ),
    );
  }
}