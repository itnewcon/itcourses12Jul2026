    
public class ReverseArray
{
    public static void main(String[] args) {
        int[] numbers = {10, 20, 30, 40, 50};

        for(int x = 4; x >= 0; x--)
        {
            System.out.println(numbers[x]);
        }
    }
}
/*
    PS C:\code> javac ReverseArray.java
    PS C:\code> java ReverseArray
    50
    40
    30
    20
    10
*/
