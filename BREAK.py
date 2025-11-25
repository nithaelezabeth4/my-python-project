# ------------------------------------------BREAK
# for i in range(10):
#     if i==5:
#         break
#     print(i,end=" ")
    # ------------------------------------------CONTINUE
# for i in range(10):
#     if i == 5:
#         continue
#     print(i)
# -------------------------------------------------WHILE LOOP
# n=0
# while n<=10:
#     print(n)
#     n=n+1
# ----------------------------------------------reverse pgm
# num=int(input("enter a number : "))
# rev=0
# while num > 0:
#     lst = num % 10
#     rev = rev * 10 + lst
#     num = num // 10
#     print(f"reverse of digit of ={rev}")
# ----------------------------------------sum of digits
# num=int(input("enter a number : "))
# sum=0
# while num > 0:
#     lst = num % 10
#     sum+= lst
#     num = num // 10
# print(f"sum of digit of ={sum}")
# ----------------------------------------fibinocci series
n1=0
n2=1
num_seq=8
i=0
while i<num_seq:
   print(n1)
   c=n1+n2
   n1=n2
   n2=c
   i+=1