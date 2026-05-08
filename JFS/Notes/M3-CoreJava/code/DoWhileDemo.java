public class DoWhileDemo {
    public static void main(String[] args) {
        int x = 10;
        do{
            System.out.println("Iteration: " + x);
            x = x + 1;
        }while(x<=5);
    }
}

/*
PS C:\vat\StudentsWorkspace\courses\JFS\Notes\M3-CoreJava\code> java DoWhileDemo
Iteration: 1
Iteration: 2
Iteration: 3
Iteration: 4
Iteration: 5
*/