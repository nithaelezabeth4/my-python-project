# ----------------------------creation
# li=[1,2,3,4,5]
# print(li)
# list1=["nitha","nitha",2,1,11,"234",True,"kju"]
# print(type(list1))
# print(len(list1))
# ---------------comprehension:creating list from an existing iterable
# l=[x for x in range(1,101)]
# print(l)
# print(type(l))
# print(len(l))
# l=[x for x in range(1,101,2)]
# print(l)
# l=[i for i in "nitha"]
# print(l)
# ---------------------list
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# # ----------------------index
# print(list1[0])   # first element → "vami"
# print(list1[1])   # second element → "vami"
# print(list1[-1])  # last element → True
#
# # ------------------------slicing
# print(list1[1:6]) # index 1 to 5 → ['vami', 2, 1, 11, '234']
# print(list1[:6]) # index 0 to 5 → ['vami', 'vami', 2, 1, 11, '234']
# print(list1[1:]) # index 1 to last → ['vami', 2, 1, 11, '234', True]
# print(list1[1:7:2]) # index 1 to 6, step 2 → ['vami', 1, '234']
# print(list1[7:0:-1])# index 7 to 1 in reverse → [True, '234', 11, 1, 2, 'vami']
# print(list1[:]) # whole list → ['vami', 'vami', 2, 1, 11, '234', True]
# print(list1[::-1]) # reversed list → [True, '234', 11, 1, 2, 'vami', 'vami']
#
# a, b, c = [int(x) for x in input("enter three numbers separated by space ").split()]
# print(a)
# print(b)
# print(c)
# ---------------------------change list by index:replace
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# print(list1[0]) # index 0-ൽ ഉള്ള value → "vami"
# list1[0] = "hello" # index 0-ൽ ഉള്ളത് മാറ്റി "hello" ആക്കും
# print(list1)
# list1[-1] = 9 # last element (True) മാറ്റി 9 ആക്കും
# print(list1)
# list1[4] = 9 # index 4-ൽ ഉള്ള 11 മാറ്റി 9 ആക്കും
# print(list1)
from linecache import clearcache

# -----------------------append:append an item to last of a list
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# list1.append(2)
# print(list1)
# list1.append("varun")
# print(list1)
# list1.append(False)
# print(list1)
# list1.append(2.7)
# print(list1)

# ----------------------------insert
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# print(list1)
# list1.insert(2, "apple")
# print(list1)
# list1.insert(3, 10001)
# print(list1)
# list1.insert(1, "abcd")
# print(list1)
# --------------------extend
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# print(list1)
# list1.extend([1, 2, 3, 4, "hhhh", False])
# print(list1)
# -------------------------concatenation
# L2 = [1, 2, 3, 4, "hhhh", False]
# L1 = ["vami", "vami", 2, 1, 11, "234", True]
# c = L2 + L1
# print(c)
# *************** pop() - remove element at given index ***************
#
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# # Remove last element
# list1.pop()
# print(list1)
# # Remove element at index 0 (first element)
# list1.pop(0)
# print(list1)
# # Remove element at index -2 (second last element)
# list1.pop(-2)
# print(list1)
# # *************** remove() - remove first occurrence of a given element ***************
# list1 = ["vami", "vami", 2, 1, 11, "234", True]
# # Remove the first occurrence of value 1
# list1.remove(1)
# print(list1)
# # Remove the first occurrence of value "vami"
# list1.remove("vami")
# print(list1)
# # -------------------------------clear
# list1=["nitha","nitha",2,1,11,"234",True]
# list1.clear()
# print(list1)
# # ----------------------del
# list1-=["nitha","nitha",2,1,11,"234",True]
# del(list1)
# # -----------------------first occurence
# list1-=["nitha","nitha",2,1,11,"234",True]
# print(list1.index("nitha"))
# # ----------------------------count of an item
# list1-=["nitha","nitha",2,1,11,"234",True]
# print(list1.count("nitha"))
# # -----------------------nestedlist
# l=[[1,2,3,4],["kk","ll","hh"]]
# print(len(l))
# print(l[0])
# print(l[0][2])



















































# ----------------------------------------