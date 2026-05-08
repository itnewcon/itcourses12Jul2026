import 'package:flutter/material.dart';
import '../models/product.dart';

class CartProvider extends ChangeNotifier {

  List<Product> _items = [];

  // GET CART ITEMS
  List<Product> get items => _items;

  // ADD ITEM
  void add(Product product) {
    _items.add(product);
    notifyListeners();
  }

  // REMOVE ITEM
  void remove(Product product) {
    _items.remove(product);
    notifyListeners();
  }

  // CLEAR CART
  void clear() {
    _items.clear();
    notifyListeners();
  }

  // TOTAL PRICE
  double get total {
    double sum = 0;
    for (var item in _items) {
      sum += item.price;
    }
    return sum;
  }
}