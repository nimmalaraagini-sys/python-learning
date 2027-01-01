
# Python Learning - Day 11
# Topic: Pattern Programming using For Loop

# 1. Reverse Right-Angle Triangle

n = int(input("Enter number of rows: "))

print("\nReverse Right-Angle Triangle:")

for i in range(n, 0, -1):
    print("*" * i)


# 2. Number Triangle

print("\nNumber Triangle:")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()


# 3. Repeated Number Pattern

print("\nRepeated Number Pattern:")

for i in range(1, n + 1):
    print(str(i) * i)
