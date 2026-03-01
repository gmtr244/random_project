import java.util.ArrayList;
import java.util.List;

public class LibraryApp {
    static class Book {
        String name;
        boolean borrowed;

        Book(String name) {
            this.name = name;
            this.borrowed = false;
        }
    }

    private static final List<Book> BOOKS = new ArrayList<>();

    static {
        BOOKS.add(new Book("Clean Code"));
        BOOKS.add(new Book("Design Patterns"));
        BOOKS.add(new Book("Refactoring"));
    }

    public static String borrow(String name) {
        for (Book b : BOOKS) {
            if (b.name.equalsIgnoreCase(name) && !b.borrowed) {
                b.borrowed = true;
                return "Borrowed: " + b.name;
            }
        }
        return "Not available: " + name;
    }

    public static String list() {
        StringBuilder sb = new StringBuilder();
        for (Book b : BOOKS) {
            sb.append(b.name).append(" - ").append(b.borrowed ? "OUT" : "IN").append("\n");
        }
        return sb.toString().trim();
    }

    public static void main(String[] args) {
        if (args.length == 0 || args[0].equals("list")) {
            System.out.println(list());
            return;
        }
        if (args[0].equals("borrow") && args.length > 1) {
            String bookName = String.join(" ", java.util.Arrays.copyOfRange(args, 1, args.length));
            System.out.println(borrow(bookName));
            return;
        }
        System.out.println("Usage: list | borrow <BookName>");
    }
}
