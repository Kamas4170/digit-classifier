import java.util.Scanner;

public class GradeAnalyzer {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int totalStudents;
        System.out.print("Enter number of students: ");
        totalStudents = input.nextInt();

        double[] grades = new double[totalStudents];
        double sum = 0;

        for (int i = 0; i < totalStudents; i++) {
            System.out.print("Enter grade for student " + (i + 1) + ": ");
            grades[i] = input.nextDouble();
            sum += grades[i];
        }

        double average = sum / totalStudents;
        System.out.println("\nAverage Grade: " + average);

        System.out.println("Grade Distribution:");
        for (double grade : grades) {
            System.out.println("Grade: " + grade + " → " + getGradeLetter(grade));
        }
    }

    public static String getGradeLetter(double grade) {
        if (grade >= 90) return "A";
        else if (grade >= 80) return "B";
        else if (grade >= 70) return "C";
        else if (grade >= 60) return "D";
        else return "F";
    }
}
