
while True:
    print("\n----- PYTHON DAY 10 PRACTICE -----")
    print("1. Palindrome using while loop")
    print("2. Palindrome using for loop")
    print("3. Reverse a number")
    print("4. Original and reversed number")
    print("5. Multiplication table using for loop")
    print("6. Multiplication table using while loop")
    print("7. F-string formatting")
    print("8. Old-style formatting")
    print("9. Perfect number")
    print("10. Strong number")
    print("11. Fibonacci using swapping")
    print("12. Fibonacci using third variable")
    print("13. Fibonacci using while loop")
    print("14. Exit")

    choice=int(input("Enter your choice:"))

    # 1. Palindrome using while loop
    if choice==1:
        num=int(input("enter a number:"))
        temp=num
        rev=0

        while num>0:
            digit=num%10
            rev=rev*10+digit
            num=num//10

        if temp==rev:
            print("Palindrome")
        else:
            print("Not Palindrome")

    # 2. Palindrome using for loop
    elif choice==2:
        num=input("enter a number:")
        rev=""

        for i in num:
            rev=i+rev

        if num==rev:
            print("Palindrome")
        else:
            print("Not Palindrome")

    # 3. Reverse a number using while loop
    elif choice==3:
        num=int(input("enter a number:"))
        rev=0

        while num>0:
            digit=num%10
            rev=rev*10+digit
            num=num//10

        print("Reverse:",rev)

    # 4. Original and reversed number
    elif choice==4:
        num=int(input("enter a number:"))
        temp=num
        rev=0

        while temp>0:
            digit=temp%10
            rev=rev*10+digit
            temp=temp//10

        print("Original number:",num)
        print("Reversed number:",rev)

    # 5. Multiplication table using for loop
    elif choice==5:
        num=int(input("enter a number:"))

        for i in range(1,11):
            print(f"{num} x {i} = {num*i}")

    # 6. Multiplication table using while loop
    elif choice==6:
        num=int(input("enter a number:"))
        i=1

        while i<=10:
            print(f"{num} x {i} = {num*i}")
            i=i+1

    # 7. F-string formatting
    elif choice==7:
        num=int(input("enter a number:"))
        square=num*num
        cube=num*num*num

        print(f"Number is {num}")
        print(f"Square is {square}")
        print(f"Cube is {cube}")

    # 8. Old-style formatting
    elif choice==8:
        num=int(input("enter a number:"))
        square=num*num

        print("Number is %d" % num)
        print("Square is %d" % square)

    # 9. Perfect number
    elif choice==9:
        num=int(input("enter a number:"))
        s=0

        for i in range(1,num):
            if num%i==0:
                s=s+i

        if s==num and num>0:
            print("Perfect Number")
        else:
            print("Not a Perfect Number")

    # 10. Strong number
    elif choice==10:
        num=int(input("enter a number:"))
        temp=num
        s=0

        while temp>0:
            digit=temp%10
            fact=1

            for i in range(1,digit+1):
                fact=fact*i

            s=s+fact
            temp=temp//10

        if s==num and num>0:
            print("Strong Number")
        else:
            print("Not a Strong Number")

    # 11. Fibonacci using swapping
    elif choice==11:
        n=int(input("enter number of terms:"))
        a=0
        b=1

        for i in range(n):
            print(a,end=" ")
            a,b=b,a+b
        print()

    # 12. Fibonacci using third variable
    elif choice==12:
        n=int(input("enter number of terms:"))
        a=0
        b=1

        for i in range(n):
            print(a,end=" ")
            t=a+b
            a=b
            b=t
        print()

    # 13. Fibonacci using while loop
    elif choice==13:
        n=int(input("enter number of terms:"))
        a=0
        b=1
        i=0

        while i<n:
            print(a,end=" ")
            t=a+b
            a=b
            b=t
            i=i+1
        print()

    elif choice==14:
        print("Thank you for practising Python!")
        break

    else:
        print("Invalid choice")
