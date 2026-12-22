
# 1. Exponential operator
base = 2
exp = 3
res = base ** exp
print(res)

# Power function
r = pow(5, 2)
print(r)

# User input with power function
base = int(input("Enter base: "))
exponential = int(input("Enter exponential value: "))
r = pow(base, exponential)
print(r)


# 2. Convert total days into years, months and days
days = int(input("Enter total days: "))

years = days // 365
remainingdays = days % 365

months = remainingdays // 30
remainingdays = remainingdays % 30

print(years, months, remainingdays)


# 3. Convert minutes into days, hours and minutes
minutes = int(input("Enter minutes: "))

days = minutes // 1440
remainingdays = minutes % 1440

hours = remainingdays // 60
remainingminutes = remainingdays % 60

print(f"Days: {days}, Hours: {hours}, Remaining Minutes: {remainingminutes}")


# 4. Reverse a two-digit number and add it to original
num = int(input("Enter number: "))

last_digit = num % 10
first_digit = num // 10

reverse = last_digit * 10 + first_digit

print(reverse + num)


# 5. GST calculation (18%)
n = int(input("Enter cost: "))

gst = n * (18 / 100)
total = n + gst

print(f"GST: {gst}")
print(f"Total: {total}")


# 6. GST with user-input percentage
product = int(input("Enter product price: "))
gst = int(input("Enter GST percentage: "))

gst_prc = (gst / 100) * product

print("GST:", gst_prc)
print("Total:", product + gst_prc)


# 7. Relational operators
print(10 > 5)
print(10 < 5)
print(10 <= 10)
print(10 >= 10)

# Equality operators
print(10 == 10)
print(10 != 10)
print(10 != 5)


# 8. Logical operators
print(10 > 5 and 10 > 7)
print(10 > 5 and 10 > 11)

result = 10 > 5 and 10 > 7 and 15 > 5
print(result)

result = 10 > 11 and 10 > 7 and 15 > 5
print(result)

# AND without only Boolean operands
result = 10 > 5 and 2
print(result)


# 9. Variable reassignment
a = 10
b = 20
a = b
print(a, b)

# Changing data type
a = 10
a = "python"
print(type(a))

# Type of arithmetic result
a = 10
b = 3.5
print(type(a + b))

# Boolean conversion
a = 0
b = 100
print(bool(a), bool(b))


# 10. Swapping variables
a = 10
b = 20
c = 30

a, b, c = c, a, b
print(a, b, c)


# 11. Comparing data types
a = 10
b = 10.0

print(type(a) == type(b))
