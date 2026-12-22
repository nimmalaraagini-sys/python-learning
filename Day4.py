
# Conditional operators / Logical AND operator

print(11 > 10 and 1)
print(11 > 10 and 1 and 11 < 15)

print(11 > 5 and 2 and 11 < 20)

print(11 > 5 and 2 and 5)  # Constant values are treated as True

print(12 > 10 and 10 != 10 and 6)  # Stops at first False

print(15 > 2 and 10 == 10 and 9)

print(15 > 12 and 0 and 9)  # 0

k = 1122
print(22 > 11 and k and -1)  # -1

print(15 > 12 and 10 > 12 and 1)  # False


# Logical OR operator

print(15 > 12 or 10 > 12 or 1)  # True

print(12 > 5 or 10 > 12 or 10 < 12)

print(12 > 15 or 1 or 10 < 12)

print(15 > 10 and 12 < 15)  # True
print(20 > 40 or 12 > 10)  # True
print(18 > 15 or 3)  # True
print(19 > 20 or 6)  # 6

print(3 or 4 or 6)  # 3
print(12 > 34 or 34 > 56 or 7)  # 7

print(0 or 23 > 67)  # False
print(0 or 23 > 12)  # True
print(0 or 23 > 67 or 4)  # 4
print(0 or 2 > 12 or 0)  # 0


# NOT operator

r = 13 > 12
print(not r)
print(r)

k = 22
result = not k
print(result)
print(k)


# Membership operators - in, not in

s = "python is easy language."

print("is" in s)       # True
print("IS" in s)       # False
print("popular" in s)  # False
print("populae" not in s)  # True
print("easy" not in s)  # False


# Identity operators - is, is not

a = 10
b = 10

print(id(a))
print(id(b))

print(a is b)
print(a is not b)

# Another example

s = "20"
d = 20

print(s is d)
print(s is not d)

a = 50
b = a

print(a is b)


# Problem statement: Currency notes - 500, 200, 100

a = int(input("Enter amount: "))

note5 = a // 500
remain = a % 500

note2 = remain // 200
remain2 = remain % 200

note3 = remain2 // 100

print("500 notes:", note5)
print("200 notes:", note2)
print("100 notes:", note3)
print("Total:", a)


# Unary operator - negative unary (-)

k = 50
r = -k
print(r)


# Bitwise AND operator

a = 25
b = 17
print(a & b)

aa = 30
b = 25
print(a & b)


# Bitwise OR operator

a = 7
b = 9
print(a | b)

print(27 | 15)
print(33 | 19)


# Bitwise XOR operator

print(22 ^ 20)
print(7 ^ 9)


# Bitwise NOT operator

print(~5)
print(~14)
print(~20)
print(~-2)
print(~-0)


# Bitwise Left Shift operator

print(7 << 5)
print(5 << 2)
print(17 << 4)
