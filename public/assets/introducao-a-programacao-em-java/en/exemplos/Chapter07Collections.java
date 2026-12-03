import java.util.ArrayList;
import java.util.List;

public class Chapter07Collections {
    public static void main(String[] args) {
        List<String> history = new ArrayList<>();
        history.add("hi");
        history.add("help");
        history.add("tip");

        for (String message : history) {
            System.out.println("User: " + message);
        }

        String last = history.get(history.size() - 1);
        System.out.println("Last message: " + last);
        System.out.println("Total: " + history.size());
    }
}
