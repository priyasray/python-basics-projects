import numpy as np
import csv

# Student Class
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = np.array(marks)
        self.total = np.sum(self.marks)
        self.average = np.mean(self.marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.average >= 80:
            return "A+"
        elif 60 <= self.average < 80:
            return "A"
        elif 50 <= self.average < 60:
            return "A-"
        elif 40 <= self.average < 50:
            return "B"
        elif 33 <= self.average < 40:
            return "C"
        else:
            return "F"
        
    def display(self):
        print(f"Name: {self.name}, Roll: {self.roll_no}")
        print(f"Marks: {self.marks}")
        print(f"Total: {self.total}, Average: {self.average}, Grade: {self.grade}")
        print()

# Student Management System
class Student_Management:
    def __init__(self):
        self.students = []

    def add_student(self):
        try:
            subjects = ["Math", "English", "Science", "Bangla", "History"]
            marks = []
            name = input("Enter Student Name: ").strip()
            roll_no = input("Enter Roll Number: ")
            for subject in subjects:
                marks_input = float(input(f"Enter marks for {subject}: "))  # fixed typo
                marks.append(marks_input)
            student_info = Student(name, roll_no, marks)
            self.students.append(student_info)

        except ValueError:
            print("Invalid input! Marks or Roll Number should be numbers.\n")

    def display_students_info(self):
        if not self.students:
            print("No student data available.\n")
            return
        for student in self.students:
            student.display()

    def search_student(self):  # fixed spelling
        roll_no = input("Enter Roll Number to search: ")  # fixed spelling
        for student in self.students:
            if student.roll_no == roll_no:  # fixed comparison
                student.display()
                return
        print("Student not found\n")
    
    def delete_student(self):
        roll_no = input("Enter Roll Number to search: ")
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                return
        print("Student not found\n")

    def save_to_file(self, filename="Student.csv"):
        try:
            with open(filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Name", "Roll No", "Marks", "Total", "Average", "Grade"])
                for s in self.students:
                    writer.writerow([s.name, s.roll_no, list(s.marks), s.total, s.average, s.grade])
            print(f"Data saved to {filename}\n")

        except Exception as e:
            print("Error loading file:", e)

    def load_from_file(self, filename="Student.csv"):
        try:
            with open(filename, "r") as f:
                reader = csv.DictReader(f)
                self.students = []
                for row in reader:
                    marks = list(map(float, row.get("Marks").strip("[]").replace(" ", "").split(",")))  # safer conversion
                    student = Student(row["Name"], row["Roll No"], marks)
                    self.students.append(student)
            print(f"Data loaded from {filename}\n")

        except FileNotFoundError:
            print("File not found!\n")

        except Exception as e:
            print("Error loading file:", e)

    def class_statistics(self):
        if not self.students:
            print("No student data available.\n")
            return
        all_marks = np.array([s.marks for s in self.students])  
        class_avg = np.mean(all_marks, axis=0)
        class_highest = np.max(all_marks, axis=0)
        class_lowest = np.min(all_marks, axis=0)
        std_dev = np.std(all_marks, axis=0)

        print("Class Statistics by Subject:")
        print("Average:", class_avg)
        print("Highest:", class_highest)
        print("Lowest:", class_lowest)
        print("Standard Deviation:", std_dev)
        print()

        sorted_students = sorted(self.students, key=lambda s: s.total, reverse=True)
        print("Top 3 Students:")
        for s in sorted_students[:3]:
            s.display()

# Main function
def main():
    system = Student_Management()

    while True:  
        print("\n--- Student Performance Analysis System ---")
        print("1. Add Student")
        print("2. Display Students Info")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Save To File")
        print("6. Load From File")
        print("7. Class Statistics")
        print("0. Exit")

        user_choice = input("Enter your choice: ").strip()  # fixed typo

        if user_choice == "1":
            system.add_student()
        elif user_choice == "2":
            system.display_students_info()
        elif user_choice == "3":
            system.search_student()  # fixed spelling
        elif user_choice == "4":
            system.delete_student()
        elif user_choice == "5":
            system.save_to_file()
        elif user_choice == "6":
            system.load_from_file()
        elif user_choice == "7":
            system.class_statistics()
        elif user_choice == "0":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
