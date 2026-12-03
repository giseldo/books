public class Chapter12Inheritance {
    static abstract class BotMessage {
        private final String category;

        protected BotMessage(String category) {
            this.category = category;
        }

        public String getCategory() {
            return category;
        }

        public abstract String text();
    }

    static final class Greeting extends BotMessage {
        Greeting() {
            super("greeting");
        }

        @Override
        public String text() {
            return "Hello! Ready to study Java?";
        }
    }

    static final class Tip extends BotMessage {
        Tip() {
            super("tip");
        }

        @Override
        public String text() {
            return "Keep methods small and testable.";
        }
    }

    public static void main(String[] args) {
        BotMessage message = new Tip();
        System.out.println(message.getCategory());
        System.out.println(message.text());
    }
}
