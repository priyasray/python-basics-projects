# Student performance & Data Analysis System
import numpy as np
import pandas as pd
import os
import time
class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = np.array(marks)
        self.avg = np.mean(marks)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.avg >= 80:
            return "A+"
        if self.avg >= 60:
            return "A"
        if self.avg >= 50:
            return "A-"
        if self.avg >= 40:
            return "B"
        if self.avg >= 33:
            return "C"
        else:
            return "F"
        
    def get_info(self):
        stdudent_info = {"Name": self.name,
                "Roll": self.roll,
                "Marks": self.marks.tolist(),
                "Average": self.avg,
                "Grade": self.grade}
        
        return stdudent_info
    
class StudentSystem:
    def __init__(self):
        self.student = []

    def add_student(self,name, roll, marks):
        student_info = Student(name, roll, marks)
        self.student.append(student_info)

    def dataframe(self):
        data = [s.get_info() for s in self.student]
        df = pd.DataFrame(data)
        marks_df = pd.DataFrame(df["Marks"].tolist(), columns=["Math", "Physics", "Chemistry"])
        df = df.drop(columns=["Marks"]).join(marks_df)
        return df
    
    def save_csv(self, filename="students.csv"):
        df = self.dataframe()
        df.to_csv(filename, index=False)
        print("Loading", end="")
        [print(".", end="", flush=1) or time.sleep(0.5) for i in range(5)]
        print()
        print(f"Data saved to {filename}")

    def load_csv(self, filename="students.csv"):
        if os.path.exists(filename):
            df = pd.read_csv(filename)
            print("Loading", end="")
            [print(".", end="", flush=1) or time.sleep(0.5) for i in range(5)]
            print()
            print(f"Loaded data:\n{df.head()}")
            return df
        
        else:
            print("File not found!")
            return None

    def analyze_data(self):
        df = self.dataframe()
        print("\n--- Basic Statistics ---")
        print(df.describe())

        print("\n --- Top Students ---")
        top_student = df.nlargest(3, "Average")
        print(top_student)

        print("\n--- Subject Wise Average ---")
        print(df[["Math", "Physics", "Chemistry"]].mean())

        print("\n--- Grade Distribution ---")
        print(df["Grade"].value_counts())


def main():
    system = StudentSystem()

    system.add_student("Rahim", "12431164", [99,68,80])
    system.add_student("Karim", "12531164", [89,78,86])
    system.add_student("Mahim", "12631164", [89,69,70])
    system.add_student("Ebrahim", "17431164", [69,88,60])
    system.add_student("Rahima", "12439164", [89,69,86])

    system.save_csv()
    system.load_csv()
    system.analyze_data()

if __name__ == "__main__":
    main()