import 'package:flutter/material.dart';
import '../core/cart.dart';

class CartScreen extends StatefulWidget {
  @override
  _CartScreenState createState() => _CartScreenState();
}

class _CartScreenState extends State<CartScreen> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Cart")),
      body: Column(
        children: [
          Expanded(
            child: ListView.builder(
              itemCount: Cart.items.length,
              itemBuilder: (context, index) {
                final item = Cart.items[index];

                return ListTile(
                  title: Text(item.title),
                  subtitle: Text("₹ ${item.price}"),
                  trailing: IconButton(
                    icon: Icon(Icons.delete),
                    onPressed: () {
                      setState(() {
                        Cart.remove(item);
                      });
                    },
                  ),
                );
              },
            ),
          ),
          Text(
            "Total: ₹ ${Cart.totalPrice()}",
            style: TextStyle(fontSize: 20),
          ),
          SizedBox(height: 20),
        ],
      ),
    );
  }
}