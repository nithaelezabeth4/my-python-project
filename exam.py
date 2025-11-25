# 1.------------------------------prime or not
n = int(input("Enter a number: "))
if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print("It is not prime")
            break
    else:
        print("It is prime")
else:
    print("It is not prime")
# 2.-------------------------------count the number of words
a=input("enter the sentence")
b=a.split()
print("number of words:",len(b))
# 3.---------------------write code
# 4.--------------print pattern

