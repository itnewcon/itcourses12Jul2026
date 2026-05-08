
public class IfElseDemo
{
    public static void main(String[] args) {
        int number = 0;

        if (number > 0) {
            System.out.println("The number is positive.");
        } else if (number < 0) {
            System.out.println("The number is negative.");
        } else {
            System.out.println("The number is zero.");
        }
    }
}
/*
javac IfElseDemo.java  -> Compiles your source file and produce Bytecode file IfElseDemo.class
java -> Java Runtime (JVM) it will run .class file

Run:
PS C:\code> javac IfElseDemo.java
PS C:\code> java IfElseDemo
The number is zero.
*/