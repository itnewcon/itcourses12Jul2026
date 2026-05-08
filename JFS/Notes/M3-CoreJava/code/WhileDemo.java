public class WhileDemo {
    public static void main(String[] args) {
        // initialization; condition; increment/decrement
        int x = 1;
        while (x <= 5) {
            System.out.println("Iteration: " + x);
            x = x + 1;
        }
    }
}
/*
PS C:\code> javac WhileDemo.java
PS C:\code> java WhileDemo
Iteration: 1
Iteration: 2
Iteration: 3
Iteration: 4
Iteration: 5
*/