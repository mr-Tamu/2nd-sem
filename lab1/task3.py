# Task 3: Data Manipulation inside __init__

class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

        # calculate average grade
        self.average_grade = sum(grades) / len(grades)
 
student1 = Student("Anabell", [85, 98, 95])

print("Name:", student1.name)
print("Grades:", student1.grades)
print("Average Grade:", student1.average_grade)
