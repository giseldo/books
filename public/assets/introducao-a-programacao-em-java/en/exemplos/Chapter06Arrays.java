public class Chapter06Arrays {
    public static void main(String[] args) {
        double[] grades = {7.0, 8.5, 10.0, 6.5};
        double sum = 0.0;
        double highest = grades[0];

        for (double grade : grades) {
            sum += grade;
            if (grade > highest) {
                highest = grade;
            }
        }

        double average = sum / grades.length;
        System.out.printf("Average: %.2f%n", average);
        System.out.printf("Highest grade: %.2f%n", highest);
    }
}
