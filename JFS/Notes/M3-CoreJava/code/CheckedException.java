import java.io.*;  
public class CheckedException {
    public static void main(String[] args) {
            try
            {
                int num = 5 / 0; 
            }catch(ArithmeticException e)
            {
                System.out.println("Divide by zero not possible.");
            }

            try {
                FileInputStream file = new FileInputStream("nonexistnt.txt");
            } catch (FileNotFoundException e) {
                System.out.println("File not found!");
            }

            System.out.println("File Closed.");
    }
}