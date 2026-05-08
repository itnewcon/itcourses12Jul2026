    import java.sql.*;

    public class InsertStudent {
        public static void main(String[] args) {
            try {
                Class.forName("com.mysql.cj.jdbc.Driver");

                Connection con = DriverManager.getConnection(
                    "jdbc:mysql://localhost:3306/college",
                    "root",
                    "root"
                );

                String query = "INSERT INTO student(name, age) VALUES(?, ?)";
                
                PreparedStatement ps = con.prepareStatement(query);
                ps.setString(1, "Rahul");
                ps.setInt(2, 22);

                int rows = ps.executeUpdate();

                System.out.println(rows + " record inserted");                    
                 con.close();

            } catch (Exception e) {
                System.out.println(e);
            }
        }
    }


    