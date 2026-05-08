package Notes.M1.prj;

import java.util.Scanner;

public class OrderServiceDemo{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter Order Amount:");
        double amount = sc.nextDouble();

        double deliveryCharge = calculateDelivery(amount);

        System.out.println("Delivery Charege = "+deliveryCharge);
        System.out.println("Total Amount = "+(amount + deliveryCharge));

    }

    public static double calculateDelivery(double amount)
    {
        if(amount > 500){
            return 0;
        }else{
            return 50;
        }
    }

}