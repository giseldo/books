# Database Integration

*Chatbots that access and query real data*

## 21.1 Learning objectives

By the end of this chapter, you should be able to:

- explain why chatbots need access to external data;
- use SQL to query relational databases;
- implement SQLite integration in Java using JDBC;
- prevent SQL injection attacks;
- translate natural language messages into SQL queries;
- build a chatbot that responds using real database records.

## 21.2 Why do chatbots need data?

Modern chatbots do more than just chat—they also:

- **Search for information**: “What are the Italian restaurants in my area?”
- **Make reservations**: “I want to book a table for tomorrow at 8:00 PM”
- **Plan trips**: “I need a flight from New York to Chicago”
- **Provide recommendations**: “What is the highest-rated restaurant?”

To perform these tasks, chatbots need to access external databases or APIs.

## 21.3 Basic SQL

SQL (Structured Query Language) is the standard language for querying and managing relational databases.

### 21.3.1 The SELECT statement

``` sql
SELECT * FROM restaurants;
SELECT name, price_range FROM restaurants WHERE area = 'downtown';
```

### 21.3.2 Operators

- `=` (equal), `<>` (not equal)
- `<`, `>`, `<=`, `>=` (comparisons)
- `AND`, `OR`, `NOT` (logical operators)
- `LIKE` (pattern matching): `'P%'`, `'%house%'`
- `IN` (list membership): `IN ('north', 'south')`

## 21.4 SQLite with Java

SQLite is a lightweight relational database that stores the entire database in a single local file.

### 21.4.1 JDBC dependency

Download the driver from: [SQLite JDBC](https://github.com/xerial/sqlite-jdbc)

### 21.4.2 Example 1: Basic connection and query

Complete source file: [DatabaseExample.java](assets/introducao-a-programacao-em-java/en/exemplos/part3/DatabaseExample.java).

``` java
import java.sql.*;

public class DatabaseExample {
    private static final String DB_URL = "jdbc:sqlite:restaurants.db";

    public static void main(String[] args) {
        try (Connection conn = DriverManager.getConnection(DB_URL);
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery("SELECT id, name, rating FROM restaurants")) {

            System.out.println("Restaurants:");
            while (rs.next()) {
                System.out.printf("%d - %s (%.1f★)%n",
                    rs.getInt("id"),
                    rs.getString("name"),
                    rs.getDouble("rating"));
            }
        } catch (SQLException e) {
            System.err.println("Error: " + e.getMessage());
        }
    }
}
```

### 21.4.3 Creating the database

Complete source file: [CreateDatabase.java](assets/introducao-a-programacao-em-java/en/exemplos/part3/CreateDatabase.java).

``` java
import java.sql.*;

public class CreateDatabase {
    public static void main(String[] args) {
        String url = "jdbc:sqlite:restaurants.db";

        try (Connection conn = DriverManager.getConnection(url);
             Statement stmt = conn.createStatement()) {

            stmt.execute("CREATE TABLE IF NOT EXISTS restaurants (" +
                "id INTEGER PRIMARY KEY AUTOINCREMENT," +
                "name TEXT NOT NULL," +
                "price_range TEXT CHECK(price_range IN ('cheap', 'medium', 'expensive'))," +
                "area TEXT CHECK(area IN ('north', 'south', 'east', 'west', 'downtown'))," +
                "rating REAL)");

            stmt.executeUpdate("INSERT INTO restaurants (name, price_range, area, rating) VALUES " +
                "('Pizza Place', 'medium', 'downtown', 4.5)," +
                "('Sushi Corner', 'expensive', 'north', 4.8)");

            System.out.println("Database created successfully!");
        } catch (SQLException e) {
            System.err.println("Error: " + e.getMessage());
        }
    }
}
```

## 21.5 Preventing SQL Injection

**NEVER** use string concatenation to build SQL queries from user input:

``` java
// VULNERABLE!
String sql = "SELECT * FROM restaurants WHERE area = '" + userInput + "'";
```

### 21.5.1 Example 2: Prepared Statements (SAFE)

Complete source file: [SafeQuery.java](assets/introducao-a-programacao-em-java/en/exemplos/part3/SafeQuery.java).

``` java
import java.sql.*;

public class SafeQuery {
    public static void main(String[] args) {
        String url = "jdbc:sqlite:restaurants.db";

        try (Connection conn = DriverManager.getConnection(url)) {
            String sql = "SELECT * FROM restaurants WHERE area = ?";
            PreparedStatement pstmt = conn.prepareStatement(sql);
            pstmt.setString(1, "downtown"); // Safe parameter binding
            ResultSet rs = pstmt.executeQuery();

            while (rs.next()) {
                System.out.println(rs.getString("name"));
            }
        } catch (SQLException e) {
            System.err.println("Error: " + e.getMessage());
        }
    }
}
```

**Always use Prepared Statements for queries that include user-supplied parameters!**

## 21.6 Restaurant Search Chatbot

### 21.6.1 Example 3: Translating messages into SQL

``` java
import java.sql.*;
import java.util.*;

public class RestaurantBot {
    private static final String DB_URL = "jdbc:sqlite:restaurants.db";

    private static Map<String, String> extractParams(String message) {
        Map<String, String> params = new HashMap<>();
        message = message.toLowerCase();

        if (message.contains("cheap") || message.contains("affordable") || message.contains("budget"))
            params.put("price", "cheap");
        else if (message.contains("medium") || message.contains("moderate"))
            params.put("price", "medium");
        else if (message.contains("expensive") || message.contains("luxury"))
            params.put("price", "expensive");

        if (message.contains("downtown") || message.contains("center")) params.put("area", "downtown");
        if (message.contains("north")) params.put("area", "north");
        if (message.contains("south")) params.put("area", "south");
        if (message.contains("east")) params.put("area", "east");
        if (message.contains("west")) params.put("area", "west");
        if (message.contains("pizza")) params.put("food", "pizza");
        if (message.contains("sushi")) params.put("food", "sushi");

        return params;
    }

    public static String process(String message) {
        try {
            Map<String, String> params = extractParams(message);

            if (params.isEmpty()) {
                return "Tell me what you're looking for. Example: 'cheap pizza downtown'";
            }

            StringBuilder sql = new StringBuilder("SELECT * FROM restaurants WHERE 1=1");
            List<String> values = new ArrayList<>();

            if (params.containsKey("food")) {
                sql.append(" AND name LIKE ?");
                values.add("%" + params.get("food") + "%");
            }
            if (params.containsKey("price")) {
                sql.append(" AND price_range = ?");
                values.add(params.get("price"));
            }
            if (params.containsKey("area")) {
                sql.append(" AND area = ?");
                values.add(params.get("area"));
            }

            sql.append(" ORDER BY rating DESC");

            List<Map<String, Object>> results = new ArrayList<>();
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

            if (results.isEmpty()) {
                return "I couldn't find anything matching those criteria.";
            } else if (results.size() == 1) {
                Map<String, Object> r = results.get(0);
                return String.format("I found: %s (%s, %s, %.1f★)",
                    r.get("name"), r.get("price_range"), r.get("area"), r.get("rating"));
            } else {
                StringBuilder sb = new StringBuilder();
                sb.append("I found " + results.size() + " options:\n");
                for (Map<String, Object> r : results) {
                    sb.append(String.format("  - %s (%.1f★)\n", r.get("name"), r.get("rating")));
                }
                return sb.toString();
            }

        } catch (SQLException e) {
            return "Error: " + e.getMessage();
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.println("Restaurant Bot. Type 'exit' to quit.");

        while (true) {
            System.out.print("User: ");
            String input = scanner.nextLine();
            if (input.equalsIgnoreCase("exit")) break;
            System.out.println("Bot: " + process(input));
        }
        scanner.close();
    }
}
```

## 21.7 Project evolution

In this chapter, we added:

1.  Database connectivity using JDBC
2.  SQL queries to retrieve structured records
3.  Prepared Statements for security against SQL injection
4.  Natural language translation into dynamic SQL queries
5.  Parameter extraction from user messages

## 21.8 Verifiable practice

1.  Create the `restaurants.db` database with the table and sample records.
2.  Implement and run [CreateDatabase.java](assets/introducao-a-programacao-em-java/en/exemplos/part3/CreateDatabase.java) and [DatabaseExample.java](assets/introducao-a-programacao-em-java/en/exemplos/part3/DatabaseExample.java).
3.  Test [SafeQuery.java](assets/introducao-a-programacao-em-java/en/exemplos/part3/SafeQuery.java) with safe parameterized queries.
4.  Build `RestaurantBot`.
5.  Test it with different natural language queries.

**Criteria:**

- Database created properly
- Queries execute and return expected rows
- Prepared Statements used for all user input
- Chatbot responds accurately based on database contents

> **Before moving on**
>
> You should be able to:
>
> - Explain why chatbots need external data
> - Use JDBC to connect to SQLite
> - Write basic SQL queries
> - Prevent SQL injection attacks
> - Translate user messages into parameterized SQL queries

## 21.9 Resources

- [SQLite](https://www.sqlite.org/)
- [JDBC Tutorial](https://docs.oracle.com/javase/tutorial/jdbc/)
- [SQLZoo](https://sqlzoo.net/)
- [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
