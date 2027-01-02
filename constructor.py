class Student:

   def __init__(self): # Default constructor
    print("Constructor method called") 

    def __init__(self,name,cgpa): #Constructor method  # Parameterized constructor
        self.name = name #Instance properties/attributes
        self.cgpa = cgpa #Instance properties/attributes

    def get_cgpa(self): #Instance method
        return self.cgpa    

student1 = Student("John", 3.8)
student2 = Student("Alice", 3.9)
print(student1.name, student1.cgpa)
print(student2.name, student2.cgpa)     
print(student1.get_cgpa())   
print(f"{student2.name}'s CGPA is {student2.get_cgpa()}")


# In python, if you define multiple constructors in a class, only the last defined constructor will be used. In this case, the default constructor is overridden by the parameterized constructor. Therefore, when you create an instance of the Student class, you must provide the name and cgpa parameters.