public class ArraysDemo
{
    public static void main(String[] args) {
        int[] numbers = {10, 20, 30, 40, 50};

        for(int x = 0; x < 5; x++)
        {
            System.out.println(numbers[x]);
        }
    }
}
/*
    PS C:\code> javac ArraysDemo.java
    PS C:\code> java ArraysDemo
    10
    20
    30
    40
    50
*/