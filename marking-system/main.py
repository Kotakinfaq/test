from student import Student

def main():
    name = input("Enter student name: ")
    marks = float(input("Enter student marks: "))
    
    student = Student(name, marks)
    grade = student.calculate_grade()
    
    print(f"{student.name} scored {student.marks} and received grade: {grade}")

if __name__ == "__main__":
    main()
