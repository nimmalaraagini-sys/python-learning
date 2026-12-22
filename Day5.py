
# Day 5 - Python Practice


# 1. Bitwise Left Shift Operator
# Formula: value * (2 ** positions)

print(7 << 3)
print(84 << 3)
print(92 << 5)
print(7 << 2)


# 2. Bitwise Right Shift Operator
# Formula: value // (2 ** positions)

print(5 >> 2)
print(6 >> 4)
print(25 >> 7)
print(135 >> 4)
print(7 >> 2)
print(8 >> 2)
print(8 >> 4)


# 3. Questions - Operator Precedence

print(5 + 7 / 5 * 2)  # 7.8
print(7 / 5)          # 1.4
print((5 + 7 / 5) * 2)  # 12.8
print(5 + 7 // 5 * 2)  # 7 correct

print(2 ** 4 ** 2)  # 65536
print(2 ** 3 ** 2)  # 512

print(2 + 7 // 5 + 2 * 3 + 3 // 2 + 5 % 2 + 2 ** 2)  # 15

print(7 + 3 % 2 + 5 // 2 + 5 ** 2)  # 35

print(11 + 3.5 + (11 // 2 + 5 * 2) + 5 / 2 + 2 ** 5)


# Precedence and Associativity
# Note: Python follows operator precedence, not simply BODMAS.
# Parentheses have the highest priority.
# Exponentiation has higher priority than multiplication,
# division, floor division and modulus.
# Exponentiation is evaluated right to left.

print(2 ** 6 // 8 % 2)

print(9 ** 2 // 5 - 3)
print(10 + 6 - 2 % 3 + 7 - 2)
print(5 % 10 + 10 - 23 * 4 // 3)
print(5 + 5 // 5 - 5 * 5 ** 5 % 5)
print(7 % 7 + 7 // 7 - 7 * 7)


# 4. Problem Statement
# Calculate total salary where HRA is 20%
# and DA is 10% of basic salary.

# First method

base_salary = float(input("Enter salary:"))

# hra = 20
# da = 10

hra = base_salary * (20 / 100)
da = base_salary * (10 / 100)

# Another method to calculate HRA and DA

# print(base_salary * (20 / 100))
# print(base_salary * (10 / 100))

print(hra)
print(da)
print(base_salary + hra + da)


# Second method - FOR 2F

base_salary = float(input("Enter salary:"))

# hra = 20
# da = 10

hra = base_salary * (20 / 100)
da = base_salary * (10 / 100)

# Another method

# print(base_salary * (20 / 100))
# print(base_salary * (10 / 100))

print(hra)
print(da)

ts = base_salary + hra + da
print(f"{ts:.2f}")


# 5. Swapping the two numbers in different ways

# To remove last digit

n = int(input("Enter number:"))
r = n // 10
print(r)


# 6. Pseudo code - It is not actual code

a = 0
str1 = "goose"
a = len(str1)
print(a ^ 1)


# Another example

a = 8
b = 51
c = 2

c = (a ^ c) ^ (a)  # Also can write as (8 ^ 2) ^ (8)
b = b % 4

print(a + b + c)


# 3rd example

a = 15
b = 7

a = a % (a - 3)
b = b % (b - 3)

a = a % 1
b = b % 1

print(a + b)


# 4th example

x = 24
y = 8

x = x // y
z = y << x

print(z)


# 5th example

x = 2
y = 1
z = 5

a = (x and y) or (z + 1)  # If symbols are used, another answer is 6

print(a)


# 7. Conditional Statements

s = int(input("Enter number:"))

# print(10 > 5)

if 10 > s:
    print("10 is greater than", s)

print("outside if block")


# 8. Problem statement based on if condition

s = 1500
