/**
 * DatabaseManager - Database manager for the final project
 *
 * Part of Part III of the book "Introduction to Programming in Java"
 */

package chatbot;

import java.sql.*;
import java.util.*;

/**
 * Manages SQLite database connections and queries.
 */
public class DatabaseManager {

    private static final String DB_URL = "jdbc:sqlite:restaurants.db";

    /**
     * Constructor - initializes the database.
     */
    public DatabaseManager() {
        initializeDatabase();
    }

    /**
     * Initializes the database and creates the restaurants table.
     */
    private void initializeDatabase() {
        try (Connection conn = DriverManager.getConnection(DB_URL);
             Statement stmt = conn.createStatement()) {

            // Create the table if it does not exist
            stmt.execute("CREATE TABLE IF NOT EXISTS restaurants (" +
                "id INTEGER PRIMARY KEY AUTOINCREMENT," +
                "name TEXT NOT NULL," +
                "price_range TEXT CHECK(price_range IN ('cheap', 'medium', 'expensive'))," +
                "area TEXT CHECK(area IN ('north', 'south', 'east', 'west', 'downtown'))," +
                "rating REAL CHECK(rating >= 0 AND rating <= 5))");

            // Check whether sample data already exists
            ResultSet rs = stmt.executeQuery("SELECT COUNT(*) FROM restaurants");
            if (rs.next() && rs.getInt(1) == 0) {
                insertSampleData(conn);
            }

        } catch (SQLException e) {
            System.err.println("Error initializing database: " + e.getMessage());
        }
    }

    /**
     * Inserts sample data into the database.
     */
    private void insertSampleData(Connection conn) throws SQLException {
        String[] inserts = {
            "INSERT INTO restaurants (name, price_range, area, rating) VALUES ('Pizza Place', 'medium', 'downtown', 4.5)",
            "INSERT INTO restaurants (name, price_range, area, rating) VALUES ('Sushi Corner', 'expensive', 'north', 4.8)",
            "INSERT INTO restaurants (name, price_range, area, rating) VALUES ('Prime Steakhouse', 'expensive', 'south', 4.7)",
            "INSERT INTO restaurants (name, price_range, area, rating) VALUES ('Corner Diner', 'cheap', 'east', 4.2)",
            "INSERT INTO restaurants (name, price_range, area, rating) VALUES ('Italian Bistro', 'medium', 'west', 4.6)",
            "INSERT INTO restaurants (name, price_range, area, rating) VALUES ('Downtown Tavern', 'cheap', 'downtown', 4.3)"
        };

        try (Statement stmt = conn.createStatement()) {
            for (String sql : inserts) {
                stmt.execute(sql);
            }
        }
    }

    private String normalizePrice(String price) {
        String lower = price.toLowerCase();
        if (lower.equals("budget") || lower.equals("affordable")) return "cheap";
        if (lower.equals("moderate")) return "medium";
        if (lower.equals("luxury") || lower.equals("gourmet") || lower.equals("premium")) return "expensive";
        return lower;
    }

    private String normalizeArea(String area) {
        String lower = area.toLowerCase();
        if (lower.equals("center") || lower.equals("central")) return "downtown";
        return lower;
    }

    /**
     * Searches for restaurants matching the given parameters.
     * @param params Map of search parameters
     * @return List of matching restaurants
     * @throws SQLException If a query error occurs
     */
    public List<Map<String, Object>> searchRestaurants(Map<String, String> params) throws SQLException {
        List<Map<String, Object>> results = new ArrayList<>();

        StringBuilder sql = new StringBuilder("SELECT * FROM restaurants WHERE 1=1");
        List<String> values = new ArrayList<>();

        // Add conditions based on extracted parameters
        if (params.containsKey("food")) {
            sql.append(" AND name LIKE ?");
            values.add("%" + params.get("food") + "%");
        }
        if (params.containsKey("price")) {
            sql.append(" AND price_range = ?");
            values.add(normalizePrice(params.get("price")));
        }
        if (params.containsKey("area")) {
            sql.append(" AND area = ?");
            values.add(normalizeArea(params.get("area")));
        }
        if (params.containsKey("restaurant")) {
            sql.append(" AND name = ?");
            values.add(params.get("restaurant"));
        }

        sql.append(" ORDER BY rating DESC");

        // Execute the query safely with a PreparedStatement
        try (Connection conn = DriverManager.getConnection(DB_URL);
             PreparedStatement pstmt = conn.prepareStatement(sql.toString())) {

            for (int i = 0; i < values.size(); i++) {
                pstmt.setString(i + 1, values.get(i));
            }

            try (ResultSet rs = pstmt.executeQuery()) {
                ResultSetMetaData meta = rs.getMetaData();

                while (rs.next()) {
                    Map<String, Object> row = new HashMap<>();
                    for (int i = 1; i <= meta.getColumnCount(); i++) {
                        row.put(meta.getColumnName(i), rs.getObject(i));
                    }
                    results.add(row);
                }
            }
        }

        return results;
    }

    /**
     * Looks up a restaurant by exact name.
     * @param name The restaurant name
     * @return Map with restaurant data, or null if not found
     * @throws SQLException If a query error occurs
     */
    public Map<String, Object> getRestaurantByName(String name) throws SQLException {
        try (Connection conn = DriverManager.getConnection(DB_URL);
             PreparedStatement pstmt = conn.prepareStatement(
                 "SELECT * FROM restaurants WHERE name = ?")) {

            pstmt.setString(1, name);

            try (ResultSet rs = pstmt.executeQuery()) {
                ResultSetMetaData meta = rs.getMetaData();

                if (rs.next()) {
                    Map<String, Object> restaurant = new HashMap<>();
                    for (int i = 1; i <= meta.getColumnCount(); i++) {
                        restaurant.put(meta.getColumnName(i), rs.getObject(i));
                    }
                    return restaurant;
                }
            }
        }

        return null;
    }
}
