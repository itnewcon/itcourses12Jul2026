Save User in Firestore

Add after signup:

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';

Future<void> signupAndSaveUser(String email, String password) async {

  var res = await FirebaseAuth.instance
      .createUserWithEmailAndPassword(
        email: email,
        password: password,
      );

  var user = res.user;

  await FirebaseFirestore.instance
      .collection('users')
      .doc(user!.uid)
      .set({
        'email': email,
        'createdAt': DateTime.now(),
      });
}