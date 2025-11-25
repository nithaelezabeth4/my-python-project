# name="nitha"
# age=32
# com="future optima it solutions"
# print(name,age,com)
# print("i am",com)
# print("iam",age,"years old ")
# print(f"iam {age} years old")

# add two  numbers

# a=int(input("enter a number :"))
# b=int(input("enter a number :"))
# c=a+b
# print(c)
# print("sum=",c)
# print(f"{a} + {b}={c}")

 #find sum,difference and product of two numbers

# a = int(input("enter a number :"))
# b = int(input("enter a number :"))
# c = a + b
# d = a - b
# e = a * b
#
# print(f" sum = {c}")
# print(f" product = {e}")
# print(f" diff = {d}")

# find area of rectangle

# length = int(input("Enter length of rectangle: "))
# breadth = int(input("Enter breadth of rectangle: "))
# area = length * breadth
# print(f"Area of rectangle = {area}")

# # return last digit of number

# num=int(input("enter a number:"))
# num1= num%10
# print(f"last digit = {num1}")

#find area of square

# side = float(input("Enter the side of the square: "))
# area = side ** 2
# print(f"Area of the square = {area}")

# sum of digits of 2 numbers

# num=int(input("enter 2 digit number :"))
# f=num//10
# lst=num%10
# print("sum of digit = ",lst+f)
# print(f"sum of digit of {num}")

# difference between sum of square of 2 number

# a=3
# b=2
# sum=a**2 + b**2
# square=(a+b)**2
# dif=sum-square
# print("answer=",dif)

# swap/reverse two digit number
# num = int(input("Enter a 2-digit number: "))
# tens = num // 10
# ones = num % 10
# swapped = (ones * 10) + tens
# print(f"number after  swapping digits:{swapped}")

# solve quadratic equation

# a,b,c=2,4,6
# root=(b**2-4*a*c)**0.5
# x=(-b+root)/(2*a)
# y=(-b-root)/(2*a)
# print("x=",x)
# print("y=",y)

# Work: Swap two numbers
# --------------------------------

# Method 1: Using a temporary variable
# a = int(input("Enter a number a: "))
# b = int(input("Enter a number b: "))
#
# print(f"Before swapping: a = {a}, b = {b}")
#
# # swapping with temp
# c = a
# a = b
# b = c
#
# print(f"After swapping: a = {a}, b = {b}")

# --------------------------------
# # Method 2: Parallel assignment
# # --------------------------------
# a, b = 90, 80
# print(f"Before swapping: a = {a}, b = {b}")
#
# a, b = b, a
# print(f"After swapping: a = {a}, b = {b}")


# method 3 using + - =

# a, b = 10, 20
# print(f"Before swapping: a = {a}, b = {b}")
# c=a+b
# a=c-a
# b=c-a
# print(f"After swapping: a = {a}, b = {b}")


a=90
b=90
print(a==b)
print(a is b)
c=a
print(a is c)

