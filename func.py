def myfunction():
    print("Hello from a function")
    myfunction()

    # function with parameters
def student(name, age,gender):
        print (f"student name is {name}")
        print (f"student age is {age}")
        print (f"student gender is {gender}")

        student("John",20,"male")
        student("Alice",22,"female")
# function with return value
def add(a,b):
        return a + b

result = add(5,10)
print(f"The sum is {result}")
