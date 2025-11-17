# define class
class Student:
    # constructor
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    # method to display student details
    def display(self):
        print(f"name: {self.name} age: {self.age} gender: {self.gender}")

    # method to check if the student is adult
    def check_adult(self):
        if self.age >= 18:
            return True
        else:
            return False


# create student objects
student1 = Student(name="John", age=20, gender="male")
student2 = Student(name="Alice", age=17, gender="female")

# display student details
student1.display()
student2.display()

print(f"Is {student1.name} adult? {student1.check_adult()}")
print(f"Is {student2.name} adult? {student2.check_adult()}")
class Student:  
    # Constructor - non parameterized  
    def __init__(self):  
        print("This is non parametrized constructor")  
    def show(self,name):  
        print("Hello",name)  
student = Student()  
student.show("John")      