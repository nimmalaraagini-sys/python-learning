
# Python Day 9
# Topics: For Loop and While Loop


# 1. Vowels count in a string
n = input("Enter a string: ")
c = 0

for i in n:
    if i in "aeiouAEIOU":
        c = c + 1

print("Vowels count:", c)


# 2. Calculate the average of n numbers entered by the user
n = int(input("Enter a number: "))
s = 0

for i in range(n):
    val = int(input(f"Enter value {i+1}: "))
    print(val)
    s = s + val

print("Average:", s/n)


# 3. Print all numbers between two numbers (inclusive)
# that are divisible by both x and y - Method 1

start = int(input("Enter start number: "))
end = int(input("Enter end number: "))
x = int(input("Enter x: "))
y = int(input("Enter y: "))

for i in range(start, end+1):
    if i % x == 0 and i % y == 0:
        print(i, end=" ")


# 4. Divisible by both x and y - Method 2

s = int(input("Enter a (starting) value: "))
e = int(input("Enter b (ending) value: "))
x = int(input("Enter x: "))
y = int(input("Enter y: "))

for i in range(s, e+1):
    if i % x == 0 and i % y == 0:
        print(i, end=" ")


# 5. Count number of digits in a number - While loop

n = int(input("Enter a number: "))
count = 0

while n > 0:
    n = n // 10
    count = count + 1

print("Number of digits:", count)


# 6. Count number of digits in a number - String method

s = input("Enter a number: ")
c = 0

for i in s:
    c += 1

print("Number of digits:", c)


# 7. Sum of the digits - Method 1

n = input("Enter a number: ")
total = 0

for i in n:
    total = total + int(i)

print("Sum of digits:", total)


# 8. Sum of the digits - Method 2

n = input("Enter a number: ")
s = 0

for i in n:
    s = s + int(i)

print("Sum of digits:", s)


# 9. Prime or Not Prime

n = int(input("Enter a number: "))
c = 0

for i in range(1, n+1):
    if n % i == 0:
        c = c + 1

if c == 2:
    print("Prime number")
else:
    print("Not prime")


# 10. While loop - Print Myra 5 times

i = 0

while i < 5:
    print("Myra")
    i = i + 1


# 11. Printing Myra 10 times using while loop

i = 0

while i < 10:
    print("Myra")
    i = i + 1


# 12. Printing numbers from 1 to 10

i = 1

while i < 11:
    print(i, end="  ")
    i = i + 1


# 13. Printing numbers in reverse order (10 to 1)

i = 10

while i > 0:
    print(i, end=" ")
    i = i - 1


# 14. Reverse a number - For loop

n = int(input("Enter a number: "))
rev = 0

for i in range(len(str(n))):
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

print("Reverse number:", rev)


# 15. Reverse a number - While loop

n = int(input("Enter a number: "))
rev = 0

while n:
    dgt = n % 10
    rev = rev * 10 + dgt
    n = n // 10

print("Reverse number:", rev)
