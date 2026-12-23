
# ==========================================
# DAY 6 - PYTHON CONDITIONAL STATEMENTS
# ==========================================

# 1. Check whether a number is positive, negative or zero

n = int(input("Enter a number: "))

if n > 0:
    print("Positive Number")
elif n < 0:
    print("Negative Number")
else:
    print("Zero")


# ==========================================
# 2. Calculate Bill with 20% Discount
# Discount applicable when bill is above 10000
# ==========================================

bill = float(input("Enter bill amount: "))

if bill > 10000:
    discount = bill * 20 / 100
    bill = bill - discount
    print("Discount:", discount)

print(f"Total Bill: {bill:.2f}")


# ==========================================
# 3. Check Truthy and Falsy Values
# ==========================================

if 67:
    print("Good Morning")

if 0:
    print("Good Afternoon")

if "H":
    print("Good Evening")

if "":
    print("Good Night")


# ==========================================
# 4. Find Greater Number Between Two Numbers
# ==========================================

x = int(input("Enter x: "))
y = int(input("Enter y: "))

if x > y:
    print("X is greater:", x)
elif y > x:
    print("Y is greater:", y)
else:
    print("Both numbers are equal")


# ==========================================
# 5. Check Even or Odd - Method 1
# ==========================================

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# ==========================================
# 6. Check Even or Odd - Method 2
# ==========================================

n = int(input("Enter a number: "))

if n % 2 != 0:
    print("Odd Number")
else:
    print("Even Number")


# ==========================================
# 7. Check Even or Odd Using Bitwise Operator
# ==========================================

n = int(input("Enter a number: "))

if n & 1:
    print("Odd Number")
else:
    print("Even Number")


# ==========================================
# 8. Login Authentication
# ==========================================

usr = "admin"
psw = "admin@123"

unm = input("Enter username: ")
upsw = input("Enter password: ")

if usr != unm and psw != upsw:
    print("Incorrect username and password")
    print("Access Denied")

elif usr != unm:
    print("Incorrect username")
    print("Access Denied")

elif psw != upsw:
    print("Incorrect password")
    print("Access Denied")

else:
    print("Access Granted")


# ==========================================
# 9. Display Weekdays Using If-Elif-Else
# ==========================================

n = int(input("Enter a number (1-7): "))

if n == 1:
    print("Monday")

elif n == 2:
    print("Tuesday")

elif n == 3:
    print("Wednesday")

elif n == 4:
    print("Thursday")

elif n == 5:
    print("Friday")

elif n == 6:
    print("Saturday")

elif n == 7:
    print("Sunday")

else:
    print("Invalid Number")
