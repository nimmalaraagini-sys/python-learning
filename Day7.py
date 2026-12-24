
# Python Learning Journey - Day 7
# Topic: Conditional Statements (if, elif, else)

# 1. Positive, Negative or Zero
n = int(input("Enter number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


# 2. Identify Digit, Alphabet or Special Character
char = input("Enter a character: ")

if char >= '0' and char <= '9':
    print("Digit")
elif (char >= 'A' and char <= 'Z') or (char >= 'a' and char <= 'z'):
    print("Alphabet")
else:
    print("Special Character")


# 3. Vowel or Consonant
ch = input("Enter an alphabet: ")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")


# 4. Arithmetic Operations
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
operator = input("Enter operator: ")

if operator == '+':
    print(n1 + n2)
elif operator == '-':
    print(n1 - n2)
elif operator == '/':
    if n2 != 0:
        print(n1 / n2)
    else:
        print("Cannot divide by zero")
elif operator == '*':
    print(n1 * n2)
else:
    print("Invalid operator")


# 5. Largest Among Three Numbers
n1 = int(input("Enter n1: "))
n2 = int(input("Enter n2: "))
n3 = int(input("Enter n3: "))

if n1 >= n2 and n1 >= n3:
    print(n1, "is largest")
elif n2 >= n1 and n2 >= n3:
    print(n2, "is largest")
else:
    print(n3, "is largest")


# 6. Check Same or Different Digits
n = input("Enter a three-digit number: ")

if len(n) == 3 and n.isdigit():
    if n[0] == n[1] and n[1] == n[2]:
        print("Three digits are same")
    elif n[0] == n[1] or n[1] == n[2] or n[0] == n[2]:
        print("Two digits are same")
    else:
        print("No digits are same")
else:
    print("Enter a valid three-digit number")


# 7. Count Number of Digits
n = abs(int(input("Enter a number: ")))

if n <= 9:
    print("One digit number")
elif n <= 99:
    print("Two digit number")
elif n <= 999:
    print("Three digit number")
elif n <= 9999:
    print("Four digit number")
else:
    print("More than four digits")


# 8. Username and Password Validation
usr = "admin"
psw = "admin@123"

unm = input("Enter username: ")
upsw = input("Enter password: ")

if usr != unm and psw != upsw:
    print("Incorrect username and password")
elif usr != unm:
    print("Incorrect username")
elif psw != upsw:
    print("Incorrect password")
else:
    print("Access Granted")
