# Integração com Bancos de Dados

*Chatbots que acessam e consultam dados reais*

## 21.1 Objetivos de aprendizagem

Ao concluir este capítulo, você será capaz de:

- explicar por que chatbots precisam acessar dados externos;
- usar SQL para consultar bancos de dados;
- implementar integração com SQLite em Java;
- evitar injeção de SQL;
- traduzir mensagens naturais para consultas SQL;
- criar um chatbot que responde com base em dados reais.

## 21.2 Por que chatbots precisam de dados?

Chatbots modernos não apenas conversam, eles também:

- **Buscam informações**: “Quais são os restaurantes italianos na minha área?”
- **Fazem reservas**: “Quero reservar uma mesa para amanhã às 20h”
- **Planejam viagens**: “Preciso de um voo de São Paulo para Rio”
- **Fornecem recomendações**: “Qual é o melhor restaurante?”

Para fazer isso, eles precisam acessar bancos de dados ou APIs externas.

## 21.3 SQL Básico

SQL (Structured Query Language) é a linguagem padrão para consultar bancos de dados relacionais.

### 21.3.1 Comando SELECT

``` sql
SELECT * FROM restaurantes;
SELECT nome, faixa_preco FROM restaurantes WHERE area = 'centro';
```

### 21.3.2 Operadores

- `=` (igual), `<>` (diferente)
- `<`, `>`, `<=`, `>=` (comparações)
- `AND`, `OR`, `NOT` (lógicos)
- `LIKE` (padrões): `'P%'`, `'%casa%'`
- `IN` (lista): `IN ('norte', 'sul')`

## 21.4 SQLite com Java

SQLite é um banco de dados leve que armazena o banco em um arquivo.

### 21.4.1 Dependência JDBC

Baixe o driver: [SQLite JDBC](https://github.com/xerial/sqlite-jdbc)

### 21.4.2 Exemplo 1: Conexão e consulta básica

``` java
import java.sql.*;

public class DatabaseExample {
    private static final String DB_URL = "jdbc:sqlite:restaurantes.db";
    
    public static void main(String[] args) {
        try (Connection conn = DriverManager.getConnection(DB_URL);
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery("SELECT id, nome, avaliacao FROM restaurantes")) {
            
            System.out.println("Restaurantes:");
            while (rs.next()) {
                System.out.printf("%d - %s (%.1f★)\n", 
                    rs.getInt("id"), 
                    rs.getString("nome"), 
                    rs.getDouble("avaliacao"));
            }
        } catch (SQLException e) {
            System.err.println("Erro: " + e.getMessage());
        }
    }
}
```

### 21.4.3 Criando o banco de dados

``` java
import java.sql.*;

public class CreateDatabase {
    public static void main(String[] args) {
        String url = "jdbc:sqlite:restaurantes.db";
        
        try (Connection conn = DriverManager.getConnection(url);
             Statement stmt = conn.createStatement()) {
            
            stmt.execute("CREATE TABLE IF NOT EXISTS restaurantes (" +
                "id INTEGER PRIMARY KEY AUTOINCREMENT," +
                "nome TEXT NOT NULL," +
                "faixa_preco TEXT CHECK(faixa_preco IN ('barato', 'médio', 'caro'))," +
                "area TEXT CHECK(area IN ('norte', 'sul', 'leste', 'oeste', 'centro'))," +
                "avaliacao REAL)");
            
            stmt.executeUpdate("INSERT INTO restaurantes (nome, faixa_preco, area, avaliacao) VALUES " +
                "('Pizza Place', 'médio', 'centro', 4.5)," +
                "('Sushi Corner', 'caro', 'norte', 4.8)");
            
            System.out.println("Banco criado com sucesso!");
        } catch (SQLException e) {
            System.err.println("Erro: " + e.getMessage());
        }
    }
}
```

## 21.5 Evitando Injeção de SQL

**NUNCA** use concatenação de strings para consultas com entrada do usuário:

``` java
// VULNERÁVEL!
String sql = "SELECT * FROM restaurantes WHERE area = '" + userInput + "'";
```

### 21.5.1 Exemplo 2: Prepared Statements (SEGURO)

``` java
import java.sql.*;

public class SafeQuery {
    public static void main(String[] args) {
        String url = "jdbc:sqlite:restaurantes.db";
        
        try (Connection conn = DriverManager.getConnection(url)) {
            String sql = "SELECT * FROM restaurantes WHERE area = ?";
            PreparedStatement pstmt = conn.prepareStatement(sql);
            pstmt.setString(1, "centro"); // Parâmetro seguro
            ResultSet rs = pstmt.executeQuery();
            
            while (rs.next()) {
                System.out.println(rs.getString("nome"));
            }
        } catch (SQLException e) {
            System.err.println("Erro: " + e.getMessage());
        }
    }
}
```

**Sempre use Prepared Statements para consultas com parâmetros do usuário!**

## 21.6 Chatbot de Busca de Restaurantes

### 21.6.1 Exemplo 3: Traduzindo mensagens para SQL

``` java
import java.sql.*;
import java.util.*;

public class RestaurantBot {
    private static final String DB_URL = "jdbc:sqlite:restaurantes.db";
    
    private static Map<String, String> extractParams(String message) {
        Map<String, String> params = new HashMap<>();
        message = message.toLowerCase();
        
        if (message.contains("barato") || message.contains("econômico")) 
            params.put("price", "barato");
        else if (message.contains("médio")) 
            params.put("price", "médio");
        else if (message.contains("caro")) 
            params.put("price", "caro");
            
        if (message.contains("centro")) params.put("area", "centro");
        if (message.contains("norte")) params.put("area", "norte");
        if (message.contains("pizza")) params.put("food", "pizza");
        
        return params;
    }
    
    public static String process(String message) {
        try {
            Map<String, String> params = extractParams(message);
            
            if (params.isEmpty()) {
                return "Diga o que você busca. Ex: 'pizza barata no centro';";
            }
            
            StringBuilder sql = new StringBuilder("SELECT * FROM restaurantes WHERE 1=1");
            List<String> values = new ArrayList<>();
            
            if (params.containsKey("food")) {
                sql.append(" AND nome LIKE ?");
                values.add("%" + params.get("food") + "%");
            }
            if (params.containsKey("price")) {
                sql.append(" AND faixa_preco = ?");
                values.add(params.get("price"));
            }
            if (params.containsKey("area")) {
                sql.append(" AND area = ?");
                values.add(params.get("area"));
            }
            
            sql.append(" ORDER BY avaliacao DESC");
            
            Connection conn = DriverManager.getConnection(DB_URL);
            PreparedStatement pstmt = conn.prepareStatement(sql.toString());
            
            for (int i = 0; i < values.size(); i++) {
                pstmt.setString(i + 1, values.get(i));
            }
            
            ResultSet rs = pstmt.executeQuery();
            List<Map<String, Object>> results = new ArrayList<>();
            
            ResultSetMetaData meta = rs.getMetaData();
            while (rs.next()) {
                Map<String, Object> row = new HashMap<>();
                for (int i = 1; i <= meta.getColumnCount(); i++) {
                    row.put(meta.getColumnName(i), rs.getObject(i));
                }
                results.add(row);
            }
            
            conn.close();
            
            if (results.isEmpty()) {
                return "Não encontrei nada com esses critérios.";
            } else if (results.size() == 1) {
                Map<String, Object> r = results.get(0);
                return String.format("Encontrei: %s (%s, %s, %.1f★)",
                    r.get("nome"), r.get("faixa_preco"), r.get("area"), r.get("avaliacao"));
            } else {
                StringBuilder sb = new StringBuilder();
                sb.append("Encontrei " + results.size() + " opções:\n");
                for (Map<String, Object> r : results) {
                    sb.append(String.format("  - %s (%.1f★)\n", r.get("nome"), r.get("avaliacao")));
                }
                return sb.toString();
            }
            
        } catch (SQLException e) {
            return "Erro: " + e.getMessage();
        }
    }
    
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.println("Bot de Restaurantes. Digite 'sair' para encerrar.");
        
        while (true) {
            System.out.print("Usuário: ");
            String input = scanner.nextLine();
            if (input.equalsIgnoreCase("sair")) break;
            System.out.println("Bot: " + process(input));
        }
        scanner.close();
    }
}
```

## 21.7 Evolução do projeto

Neste capítulo, adicionamos:

1.  Conexão com bancos de dados usando JDBC
2.  Consultas SQL para buscar informações
3.  Prepared Statements para segurança
4.  Tradução de linguagem natural para SQL
5.  Extração de parâmetros de mensagens

## 21.8 Prática verificável

1.  Crie o banco `restaurantes.db` com a tabela e dados
2.  Implemente o `CreateDatabase`
3.  Teste o `SafeQuery` com parâmetros seguros
4.  Desenvolva o `RestaurantBot`
5.  Teste com diferentes consultas

**Critérios:** - Banco criado corretamente - Consultas funcionam - Prepared Statements usados - Chatbot responde corretamente

> **Antes de avançar**
>
> Você deve ser capaz de: - Explicar por que chatbots precisam de dados externos - Usar JDBC para conectar ao SQLite - Criar consultas SQL básicas - Prevenir injeção de SQL - Traduzir mensagens para consultas SQL

## 21.9 Recursos

- [SQLite](https://www.sqlite.org/)
- [JDBC Tutorial](https://docs.oracle.com/javase/tutorial/jdbc/)
- [SQLZoo](https://sqlzoo.net/)
- [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
