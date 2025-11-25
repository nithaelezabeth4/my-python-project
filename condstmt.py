# #
# condition stmt

# n=int(input("enter a number :"))
# if n>0:
#     print("it is postive")
#     print("hello +ve number")
# else:
#     print("it is negetive")
#     print("hello -ve number")
#     print("end")

# check wheather num is multiple of 5 or not

# num=int(input("enter a number : "))
# if num%5==0:
#     print("it is multiple of 5")
# else:
#     print("not")

# odd or even
# num=int(input())
# if num%2==0:
#     print("even")
# else:
#     print("odd")

# check number 3 digit or not
#
# num = int(input())
# if num>=100 and num<1000:
#     print("it is 3 digit")
# else:
#     print("not a 3 digit")
#
# # greatest of two number
#
# a=int(input("enter first number : "))
# b=int(input("enter second number : "))
# if a>b:
#     print(f"{a} is ")
# else:
#     print(f"{b} is ")
    #--------------------Another method

# a = int(input("enter first number : "))
# b = int(input("enter second number : "))
# print(a if a>b else b)

#elif greatest of 3

# a,b,c=66,44,11
# if a>=b and a>=c:
#     print(f"{a} is greater")
# elif b>=c:
#     print(f"{b} is greater")
# else:
#     print(f"{c} is greater")

# num = int(input("Enter a number: "))
# if num % 3 == 0 and num % 5 == 0:
#     print("meta data")
# elif num % 3 == 0:
#     print("meta")
# elif num % 5 == 0:
#     print(f"data")
# else:
#     print(f"not metada")

# read age


# age = int(input("Enter your age: "))
#
# if age in range(1,13):
#     print(f"You are a child")
# elif age in range(13,20) :
#     print(f"You are a teenager")
# elif age in range(20,60):
#     print(f"You are an adult")
# elif age >= 60:
#     print(f"You are a senior")
# else:
#     print("enter a valid age")

# find an year is leapyear or not

# year=int(input("enter a year"))
# if year%400:
#     print("leap year")
# elif year%100!=0 and year%4==0:
#     print("leap year")
# else:
#     print("not a leap year")

# withdraw amnt when
# amnt<=balance
# balance is multiple of 100
# bal=5000
# w_amt=int(input("enter amount"))
# if w_amt>bal:
#     print("insufficient bal")
# elif w_amt%100!=0:
#   print("enter amount multiple of 100")
# else:
#     bal=bal-w_amt
#     print("withdraw successful")
#     print("your current balance is:",bal)
pin=1234
bal=5000
user_pin=int(input("enter pin"))
if user_pin==pin:
    w_amnt=int(input("enter amount:"))
    if w_amnt>bal:
       print("insufficient bal")
    elif w_amnt%100!=0:
        print("enter amount multiple of 100")
    else:
        bal=bal-w_amnt
        print("withdraw successful")
        print("your current balance is",bal)
else:
    print("invalid pin number try again")


# read mark
#
# mark=int(input("enter your mark :"))
# if mark<100 and mark>=0:
#     if mark>=30:
#         print("pass")
#     if  mark>=90:
#         print("A+")
#
#     elif  mark>=80:
#         print("A")
#
#     elif  mark>=70:
#         print("B+")
#
#     elif  mark>=60:
#         print("B")
#
#     elif  mark>=50:
#         print("C+")
#
#     elif  mark>=40:
#         print("C")
#
#
#     elif  mark>=30:
#         print("D")
#     else:
#         print("fail")
#
# else:
#         print("enter a valid mark")















