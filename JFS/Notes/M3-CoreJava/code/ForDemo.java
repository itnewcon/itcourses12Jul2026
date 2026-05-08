public class ForDemo {
    public static void main(String[] args) {
        for (int x = 1; x <= 5; x=x+1) {
                System.out.println("Iteration: " + x);
        }
    }
}

/*
PS C:\code> javac .\ForDemo.java
PS C:\code> java ForDemo
Iteration: 1
Iteration: 2
Iteration: 3
Iteration: 4
Iteration: 5
*/