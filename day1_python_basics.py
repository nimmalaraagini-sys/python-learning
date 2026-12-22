
# Day 1 - Python Basics

# 1. Print Statement
print("Python programming language")

# 2. Data Types
print(10, -10, 0)          # Integer
print(20.5)                # Float
print("R")                 # String
print(True)                # Boolean

# 3. Variables
name = "RINA"
rollno = "24KP1A6166"
email = "example@gmail.com"
branch = "AIML"
section = "B"

print("Name    :", name, end="        ")
print("Rollno  :", rollno)
print("Email   :", email, end="   ")
print("Branch  :", branch)
print("Section :", section)

# 4. String Concatenation
lang = "Python programming language"
print("Hello-HeHe", lang)

# 5. User Input
name = input("Enter your name: ")
rollno = input("Enter your Rollno: ")
email = input("Enter your Email: ")
branch = input("Enter your Branch: ")

print("Name   :", name)
print("Rollno :", rollno)
print("Email  :", email)
print("Branch :", branch)

# 6. Input Function
n1 = input("Enter first value: ")
n2 = input("Enter second value: ")

print(type(n1))
print(type(n2))

# 7. Integer Input and Addition
n1 = int(input("Enter first integer: "))
n2 = int(input("Enter second integer: "))
print("Integer addition:", n1 + n2)

# 8. Float Input and Addition
n1 = float(input("Enter first float: "))
n2 = float(input("Enter second float: "))
print("Float addition:", n1 + n2)

# 9. Type Conversion
numb1 = float(input("Enter a float value: "))
numb2 = int(input("Enter an integer value: "))

print("Addition:", numb1 + numb2)

# 10. Star Pattern
print("*****")
print("*   *")
print("*   *")
print("*****")
print("*   *")
print("*    *")
print("*     *")
