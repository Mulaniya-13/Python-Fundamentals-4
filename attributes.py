class Student:
    college_name = "ABC University" # Class attribute
    PI=3.1 # Class attribute

    def __init__(self,name,cgpa): 
        self.name = name # Instance attribute
        self.cgpa = cgpa # Instance attribute
        self.PI=3.14 # Instance attribute

student1=Student("John",3.8)
print(student1.name, student1.cgpa)
print(student1.college_name)
print(student1.PI) # Here, the instance attribute PI will be accessed instead of the class attribute PI because instance attributes take precedence over class attributes when accessed through an instance.
print(Student.PI) # Here, the class attribute PI will be accessed because it is accessed through the class itself.