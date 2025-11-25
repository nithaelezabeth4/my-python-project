set1={"abc","asdf",123,"anju",True,1,0,False}
print(type(set1))
print(set1)
print(len(set1))
# ----------------------------update method
set1={"aaa","ssss","ddd"}
set2={"abc","asdf",123,"anju",True,1}
set1.update(set2)
print(set1)









































# intersection
s={"aaa","vvv","nnn","fff","ddd"}
s1={"aaa","ggg","nnn","hhh","fff"}
s2=s1.intersection(s) # s2 = s1 ∩ s2
print(s2)

# intersection_update method
# it is a method that takes the element that present in both
s1={"aaa","vvv","nnn","fff","ddd"}
s={"aaa","ggg","nnn","hhh","fff"}
s.intersection_update(s1) # s = s ∩ s1
print(s)
# difference
s = {"aaa","vvv","nnn","fff","ddd"}
s1 = {"aaa","ggg","vvv","hhh","fff"}
s2 = s.difference(s1) # s2 = s - s1
print("s2=", s2)

# difference_update
s = {"aaa","vvv","nnn","fff","ddd"}
s1 = {"aaa","ggg","vvv","hhh","fff"}
s.difference_update(s1) # s = s - s1
print(s)

s4 = {"aaa","vvv","nnn","fff","ddd"}
s5 = {"aaa","ggg","vvv","hhh","fff"}
# symmetric_difference
s = s4.symmetric_difference(s5) # (s4 ∪ s5) - (s4 ∩ s5)
print("s=", s)

# symmetric_difference_update
s4 = {"aaa","vvv","nnn","fff","ddd"}
s5 = {"aaa","ggg","vvv","hhh","fff"}
s4.symmetric_difference_update(s5)
print(s4)


s = {"aaa", "yyy", "nnn", "fff", "ddd"}
s1 = {"aaa", "ggg", "yyy", "hhh", "fff"}
s2 = s1.union(s1) # union of two sets
print("s2 =", s2)



s6 = {"aaa", "vvv", "nnn", "fff", "ddd"}
s7 = frozenset(s6)
print(s7)
print(type(s7))
s7.update({1, 2, 3}) # Error (frozenset cannot be updated)

# remove duplicates  by convert list into set
l=[1,2,3,4,1,2,3,4]
print(l,type(l))
l=list(set(l))
print(l,type(l))




s1={1,2,3,4,5,"ffff"}
item=int(input("enter an item:"))
if item in s1:
    print(f"{item} is present in the set")
else:
    print(f"{item} not present in the set")


# Tuple Features in Python

# collection of elements like list
# defined by brackets ()
# ordered
# allow duplicates
# hetero and homo data allowed
# immutable --> not change

t = ("anju", "vami", "vasudha", 123, 123, 2, 2, 7, 8)

print(t) # prints the whole tuple
print(type(t)) # prints <class 'tuple'>
print(len(t)) # prints length of tuple

# Tuple example in Python

# Creating a tuple
t = ("anju", "vami", "vasudha", 123, "vasudha", 123, 123, 2, 2, 7, 8)

# -------------------------
# Accessing items
# -------------------------
print(t[3]) # 123 (4th element)
print(t[0]) # 'anju' (first element)
print(t[-1]) # 8 (last element)
print(t[-2]) # 7 (second last element)

# -------------------------
# Tuple slicing
# -------------------------
print(t[0:4]) # ('anju', 'vami', 'vasudha', 123)
print(t[:3]) # ('anju', 'vami', 'vasudha')
print(t[1:]) # ('vami', 'vasudha', 123, 'vasudha', 123, 123, 2, 2, 7, 8)
print(t[:]) # prints whole tuple
print(t[0:9:2]) # ('anju', 'vasudha', 'vasudha', 123, 2)


t =("anju","vami","vasudha",123,"vasudha",123,123,2,2,7,8)
print(t.index("vami"))
print(t.count("vasudha"))
#--------------------------concatenation
t =("anju","vami","vasudha",123)
print(t.count("vasudha"))
t2 = ("midhun","reshma",2345)
print(t+t2)
# ---------------------------------clear
t =("anju","vami","vasudha",123)
t.clear()
del t2
#  ------------------------deletion del
t2 = ("midhun","reshma",2345)
print(t2)
del t2
# -----------------------repetation
t=(1,2,3)
a=t*4
print(a)
# ----------------------nested tuple
t = (1, 2, 3)
t4 = (123, 345, 567)
t5 = (t, t4)
print("t5 =", t5)
print(len(t5))
print(t5[0])
print(t5[0][2])
# --------------------iteration
t=(1,2,3)
for i in t:
    print(i)
# --------------------element check
t=(1,2,3)
for 22 in t:
    print("present")
else:
    print("not")
# --------------------------------------------dictionary
# person = {
#     "Name": "Akhil",
#     "Age": 22,
#     "Address": "jhggfhfhg",
#     "Phone": 78657656,
#     "Phone": 765765,
#     "pass": True
# }
# print(person)
# print(type(person))
# print(len(person))
#
#
# # how to access key in dictionary
# y = person.items()
# print(y)
# x = person.keys()
# print(x)
# x1 = person.values()
# print(x1)
# # ----------------------get()
# x3 = person.get("Name")
# print(x3)
# x3 = person.get("Age")
# print(x3)
#
# # -------------------update method
# person.update({"Name": "anu"})
# print(person)
# person.update({"salary": 50000})
# print(person)
# # popitem() → removes the last inserted key-value pair
# print(person)
# person.popitem()
# print(person)
# # pop("key") → removes the specified key-value pair
# person.pop("Age")
# print(person)
# # clear() → deletes all key-value pairs in the dictionary
# person.clear()
# print(person)
# # ---------------delete
# del person
# # ---------------iteration
# for i in person:
#     print(i)
# # ------------------other iteration
# for i,j in person.items():
#     print(i,j)
#     # -------------key search
# if "Age" in person:
#     print("present")
#     print(person.get("Age"))
# else:
#     print("no such key")
# # --------------------
# marks = {
#     "maths": 94,
#     "english": 90,
#     "python": 78,
#     "arts": 78
# }
# print(sum(marks.values()))
# print(max(marks.values()))
# print(min(marks.values()))
# -----------------------work
n = int(input("Enter number of subjects: "))
marks = {}
for i in range(n):
    subject = input("Enter subject: ")
    mark = int(input("Enter mark: "))
    marks[subject] = mark
print(marks)
total = sum(marks.values())
print("Total marks:", total)
print("Minimum mark:", min(marks.values()))
print("Maximum mark:", max(marks.values()))
print("Average mark:", total / n)