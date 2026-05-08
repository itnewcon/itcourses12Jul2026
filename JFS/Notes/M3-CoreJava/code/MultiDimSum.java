public class MultiDimSum {
    public static void main(String[] args) {
        int[][] m = {
                { 5, 2, 3 },
                { 4, 9, 6 },
                { 7, 8, 1 }
        };

        int rows = 3;
        int cols = 3;
        int sum = 0;
        int min = m[0][0];
        int max = m[0][0];

        for(int i=0; i < rows; i++)
        {
            for( int j=0; j<cols; j++)
            {
                sum = sum + m[i][j];
                
                if( m[i][j] < min)
                {
                   min = m[i][j];   
                }

                if( m[i][j] > max)
                {
                   max = m[i][j];   
                }
            }
        }

        System.out.println("Total is: "+sum);
        System.out.println("Minimum is"+min);
        System.out.println("Maximum is"+max);

    }
}
