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