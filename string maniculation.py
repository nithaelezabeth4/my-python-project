# s="mahathma gandhi"
# print(type(s))
# print(s)
# print(len(s))
# --------------------------string indexing
# s="mahathma gandhi"
# print(s)
# print(s[0])
# print(s[-1])
# print(s[4])
# print(s[-3])
# ---------------------------string slicing
# s="mahathma gandhi"
# print(s[1:7])
# print(s[:9])
# print(s[-8:])
# print(s[:])
# print(s[1:11:2])
# print(s[::2])
# print(s[:: -1])
# print(s[::])
# ----------------------------------------sorted
# s="strings"
# s1=sorted(s)
# print(s1)
# ------------------------index: return first index occurence of a given char
# s="mahatma gandhi"
# print(s.index("h"))
# print(s.index("t"))
# print(s.index("u"))#error
# # number of occurence of a char in a string
# s="mahathma gandhi"
# print(s.count("a"))
# print(s.count("s"))
# print(s.count("i"))
# ---------------------------------------
# s="hai! how are you"
# print(s.spilt("!"))
# str1="hjkl"
# print(str1.upper())
# str2="GHJK"
# print(str2.lower())
# str="heloo i am fine"
# print(str.capitalize())
# str="288834"
# print(str.isdigit())
# str="jjnmbhggf"
# print(str.isalpha())
# str2="h8878776"
# print(str2.isalnum())
# -----------------------------string in search
# str="mahatma gandhi"
# s=input("enter character to search : ")
# if s in str:
#     print("present")
# else:
#     print("not")
#     # --------------------------------------------string iteration

# abcd = "hgfgsdfds"
# for i in abcd:
#     print(i)
#-------------------------concatenation-------------------------
# s = "hai"
# s1 = " hello"
# print(s+ s1) # Output: hai hello
# v = "vasudha"
# print(v[0]) # Output: v
# v[0] = "l" #  Error: string is immutable (cannot change characters directly)
# print(v)

# -------------work----------------------------------------

# --------------------------------program to print middle character of a string
#
# s = input("enter string : ") # mahatmagandhi
# l = len(s) # length = 7
# mid = l // 2 # 7 // 2 = 3
#
# print(f"middle char of {s} == {s[mid]}")
# print("middle char of", s, "==", s[mid])
# # --------------program to check wheather a string  is palindrome or not
# str1 = input("Enter a string: ")
# rev = str1[::-1] # string reverse
#
# if str1 == rev:
#     print("Palindrome")
# else:
#     print("Not")
# ----------------------------------swap the first and last character of a string
# str="nitha"
# swaped = str[-1] + str[1:-1] + str[0]
# print(swaped)
# ----------------------------print repeated character from a string
# str = "future optima it solutions" # input string
# rep = ""
#
# for i in str:
#     if str.count(i) > 1 and i not in rep: # check if character appears more than once
#         rep += i
#         print(f"{i}==> {str.count(1)}")
# print("repeated chars are :", rep)
text = "future optima it solutions"
rep = ""
for i in text:
    if text.count(i) > 1 and i not in rep:
        rep += i
        print(f"{i} ==> {text.count(i)}")
print("Repeated chars are:", rep)