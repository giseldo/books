/**
 * SafeQuery - Demonstration of Prepared Statements to prevent SQL injection
 * This example compares vulnerable queries with safe parameterized queries.
 *
 * Part of Part III of the book "Introduction to Programming in Java"
 *
 * Requirement: The database must be created first with CreateDatabase.java
 */

import java.sql.*;

public class SafeQuery {

    private static final String DB_URL = "jdbc:sqlite:restaurants.db";

    /**
     * VULNERABLE method - DO NOT USE!
     * This method is vulnerable to SQL injection.
     */
    public static void queryVulnerable(String area) {
        System.out.println("\n--- VULNERABLE METHOD (DO NOT USE!) ---");
        try (Connection conn = DriverManager.getConnection(DB_URL);
             Statement stmt = conn.createStatement()) {

            // String concatenation - VULNERABLE!
            String sql = "SELECT * FROM restaurants WHERE area = '" + area + "'";
            System.out.println("Executed SQL: " + sql);

            ResultSet rs = stmt.executeQuery(sql);

            System.out.println("Restaurants in area: " + area);
            while (rs.next()) {
                System.out.println("  - " + rs.getString("name"));
            }
        } catch (SQLException e) {
            System.err.println("Error: " + e.getMessage());
        }
    }

    /**
     * SAFE method - Use Prepared Statements.
     * This method prevents SQL injection.
     */
    public static void querySafe(String area) {
        System.out.println("\n--- SAFE METHOD (Use this one!) ---");
        try (Connection conn = DriverManager.getConnection(DB_URL)) {

            // Prepared Statement with placeholder parameter
            String sql = "SELECT * FROM restaurants WHERE area = ?";
            System.out.println("SQL: " + sql);
            System.out.println("Parameter: " + area);

            PreparedStatement pstmt = conn.prepareStatement(sql);
            pstmt.setString(1, area); // Safe parameter binding

            ResultSet rs = pstmt.executeQuery();

            System.out.println("Restaurants in area: " + area);
            while (rs.next()) {
                System.out.println("  - " + rs.getString("name"));
            }
        } catch (SQLException e) {
            System.err.println("Error: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        // Create the database (if it does not exist yet)
        CreateDatabase.main(new String[0]);

        // Test with normal input
        querySafe("downtown");

        // Test with malicious input - CAUSES NO HARM in the safe method!
        String maliciousInput = "downtown'; DROP TABLE restaurants; --";
        System.out.println("\n\n=== Testing with MALICIOUS input ===");
        System.out.println("Input: " + maliciousInput);

        querySafe(maliciousInput);

        System.out.println("\nNotice that the table still exists!");
        DatabaseExample.main(new String[0]);
    }
}
