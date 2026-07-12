we created a Java file called Main.java
we used the following code to print "Hello World" to the screen:

public class Main {
  public static void main(String[] args) {
    System.out.println("Hello World");
  }
}

Every line of code that runs in Java must be inside a class.

The class name should always start with an uppercase first letter. 
In our example, we named the class Main.

Java is case-sensitive. MyClass and myclass 

The name of the Java file must match the class name. 
So if your class is called Main, the file must be saved as Main.java.

This is because Java uses the class name to find and run your code. 

Any code placed inside the main() method will be executed.
main() is the starting point of every Java program.

Inside the main() method, we can use the println() method to print 
a line of text to the screen

System is a built-in Java class.
out is a member of System, short for "output".
println() is a method, short for "print line".


public class Main
{
    public static void main(String[] args)
    {
        int x = 10;
        int y = 20;

        int sum = x + y;

        System.out.println("Addition is " + sum);
    }
}

PS C:\vat\SW\CO\Java\BhavnaLekha\D2> javac Main.java
PS C:\vat\SW\CO\Java\BhavnaLekha\D2> java Main
Addition is 30