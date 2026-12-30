class Student:
    def __init__(self,name,cgpa): #Constructor method
        self.name = name #Instance properties/attributes
        self.cgpa = cgpa #Instance properties/attributes

student1 = Student("John", 3.8)
student2 = Student("Alice", 3.9)
print(student1.name, student1.cgpa)
print(student2.name, student2.cgpa)        