public class MultiDim {
    public static void main(String[] args) {
        int[][] m = {
                { 1, 2, 3 },
                { 4, 5, 6 },
                { 7, 8, 9 }
        };

        System.out.println(m[0][0]); // 1
        System.out.println(m[2][1]); // 8

        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 3; j++) {
                System.out.print(m[i][j]); // [0][0] -> 1 [0][1] -> 2 [0][2] -> 3
            }

            System.out.println();
        }
    }
}
