
# Python Day 8
# Match Case, For Loop and String Operations


# 1. Positive, Negative or Zero using Nested If-Else

n = int(input())

if n >= 0:
    if n > 0:
        print("positive num")
    else:
        print("zero")
else:
    print("negative num")


# 2. Match Case - Order Selection
# Match case is also called switch case

n = int(input("Enter number of order (1-5): "))

match n:
    case 1:
        print("chocolates")
    case 2:
        print("cakes")
    case 3:
        print("soft drink")
    case 4:
        print("cupcakes")
    case 5:
        print("snacks")
    case _:
        print("invalid")


# 3. Match Case - Days of the Week

n = int(input("Enter number of days (1-7): "))

match n:
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    case 7:
        print("sunday")
    case _:
        print("invalid")


# 4. For Loop - Print Name 5 Times

for i in range(5):
    print("sneha")
print()


# 5. For Loop - Print Numbers from 0 to 4

for i in range(5):
    print(i, end=" ")
print()


# 6. For Loop - Numbers from 1 to 9

for j in range(1, 10):
    print(j, end="")
print()


# 7. For Loop - Numbers from 1 to 9 with Step 2

for i in range(1, 10, 2):
    print(i, end="")
print()


# 8. For Loop - Numbers from 10 to 19

for i in range(10, 20):
    print(i, end=" ")
print()


# 9. For Loop - Numbers from 10 to 39 with Step 4

for i in range(10, 40, 4):
    print(i, end=" ")
print()


# 10. For Loop - Decreasing the Number

for i in range(10, 0, -1):
    print(i, end=" ")
print()


# 11. Reverse Counting with Step -4

for i in range(24, 11, -4):
    print(i, end=" ")
print()


# 12. Odd Numbers from 1 to 100

for i in range(1, 101, 2):
    print(i, end=" ")
print()


# 13. Even Numbers from 1 to 100

for i in range(2, 101, 2):
    print(i, end=" ")
print()


# 14. Odd Numbers using Modulus Operator

for i in range(2, 101):
    if i % 2 == 1:
        print(i, end=" ")
print()


# 15. Even Numbers using Modulus Operator

for i in range(2, 101):
    if i % 2 == 0:
        print(i, end=" ")
print()


# 16. Sum of Numbers from 1 to N

n = int(input())
s = 0

for i in range(1, n + 1):
    s = s + i

print(s)


# 17. Factorial of a Number

n = int(input())
s = 1

for i in range(1, n + 1):
    s = s * i

print(s)


# 18. For Loop in String

s = input("Enter a string: ")

for i in s:
    print(s)


# 19. Print Each Character in a String

s = input("Enter a string: ")

for i in s:
    print(i)


# 20. Print Vowels in a String

s = input("Enter a string: ")

for i in s:
    if i in "aeiouAEIOU":
        print(i, end=" ")
print()


# 21. Count the Vowels in a String

s = input("Enter a string: ")
count = 0

for i in s:
    if i in "aeiouAEIOU":
        count += 1

print("Number of vowels:", count)
