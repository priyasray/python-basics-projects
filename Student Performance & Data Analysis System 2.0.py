import numpy as np
import pandas as pd
import random
import time
import os

class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = np.array(marks)
        self.avg = np.mean(marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.avg > 80:
            return "A+"
        elif self.avg > 60:
            return "A"
        elif self.avg > 50:
            return "A-"
        elif self.avg > 40:
            return "B"
        elif self.avg > 33:
            return "C"
        else:
            return "F"
        
    def get_info(self):
        student_info = {"Name": self.name,
                        "Roll": self.roll,
                        "Marks": self.marks,
                        "Average": self.avg,
                        "Grade": self.grade}
        
        return student_info
    
class Student_Management:
    def __init__(self):
        self.students = []

    def add_students(self, name, roll, marks):
        student_info = Student(name, roll, marks)
        self.students.append(student_info)
        print("Loading", end="")
        [print(".", end="", flush=1) or time.sleep(0.5) for _ in range(random.randint(0, 7))]
        print(f"\n{name}'s info added successfully.")

    def dataframe(self):
        data = [s.get_info() for s in self.students]
        df = pd.DataFrame(data)
        marks_df = pd.DataFrame(df["Marks"].tolist(), columns= ["Math", "Physics", "Chemistry"])
        df = df.drop(["Marks"], axis=1).join(marks_df)
        return df
    
    def save_csv(self, filename="class_12_result.csv"):
        df = self.dataframe()
        df.to_csv(filename, index=0)
        print("Loading", end="")
        [print(".", end="", flush=1) or time.sleep(0.5) for _ in range(random.randint(0, 7))]
        print()
        print(f"Info saved to {filename} successfully.")

    def load_csv(self, filename="class_12_result.csv"):
        if os.path.exists(filename):
            df = pd.read_csv(filename)
            return df

        else:
            print("File not found on your operating system!")

        print(f"File loaded {df.head(2)}")
        return None
        
    def analyze_data(self):
        df = self.dataframe()

        print("\n---Describe Information---")
        print(df.describe())

        print("\n---Top 3 Students---")
        print(df.nlargest(3, "Average"))

        print("\n---Subject Wise Average---")
        print(df[["Math", "Physics", "Chemistry"]].mean())

        print("\n---Grade Counting---")
        print(df["Grade"].value_counts())

        print("\n---Standard Division---")
        print(df["Average"].std())


def main():
    try:
        student = Student_Management()
        std_num = int(input("Please enter the total number of students to be included: "))
        counting = 0
        for _ in range(std_num):
            counting += 1
            if counting < 10:
                print(f"\n---Enter No. 0{counting} Student Info---")
            else:
                print(f"\n---Enter No. {counting} Student Info---")
            s_name = input("Enter student name: ").strip()
            s_roll = input(f"Enter {s_name.title()}'s roll: ").strip()
            s_marks = [int(x) for x in (input(f"Enter {s_name.title()}'s Math, Physics & Chemistry marks separet by (,): ")).split(",")]
            print()
            student.add_students(s_name.title(), s_roll, s_marks)

        student.save_csv()
        student.load_csv()
        student.analyze_data()

    except Exception as e:
        print(f"An error occored: {e}")

if __name__ == "__main__":
    main()