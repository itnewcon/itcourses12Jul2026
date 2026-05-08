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