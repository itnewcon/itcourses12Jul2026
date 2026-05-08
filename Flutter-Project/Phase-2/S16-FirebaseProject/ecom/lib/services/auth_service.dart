import 'package:firebase_auth/firebase_auth.dart';
import 'package:cloud_firestore/cloud_firestore.dart';

class AuthService {

  final _auth = FirebaseAuth.instance;
  final _db = FirebaseFirestore.instance;

  // SIGNUP + SAVE TO FIRESTORE
  Future<User?> signup(String email, String password) async {

    try {

      var res = await _auth.createUserWithEmailAndPassword(
        email: email,
        password: password,
      );

      var user = res.user;

      // 🔥 SAVE USER IN FIRESTORE
      await _db.collection('users').doc(user!.uid).set({
        'uid': user.uid,
        'email': email,
        'createdAt': DateTime.now(),
      });

      return user;

    } catch (e) {
      print("Signup Error: $e");
      return null;
    }
  }

  // LOGIN
  Future<User?> login(String email, String password) async {

    try {
      var res = await _auth.signInWithEmailAndPassword(
        email: email,
        password: password,
      );

      return res.user;

    } catch (e) {
      print("Login Error: $e");
      return null;
    }
  }

  void logout() {
    _auth.signOut();
  }
}