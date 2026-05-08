import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/product.dart';

class ApiService {
  Future<List<Product>> fetchProducts() async {
    try {
      final response = await http
          .get(Uri.parse("https://fakestoreapi.com/products"))
          .timeout(const Duration(seconds: 10));

      if (response.statusCode == 200) {
        List data = json.decode(response.body);
        return data.map((e) => Product.fromJson(e)).toList();
      } else {
        throw Exception("Server error: ${response.statusCode}");
      }
    } catch (e) {
      print("API ERROR: $e");
      throw Exception("Failed to fetch products");
    }
  }
}