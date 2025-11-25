# # 1. Square all elements of a list and print in reverse order
# l1 = [1, 2, 3, 4, 5]
# a=[x**2 for x in l1]
# b=a[::-1]
# print(b)
# # 2. Find elements with frequency greater than k
# n = [1, 2, 2, 3, 3, 2, 3, 4, 5]
# k = 2
# freq ={}
# for i in n:
#     if i in freq:
#       freq[i]+=1
#     else:
#         freq[i]=1
# print("Elements with frequency greater than", k, ":")
# for key,val in freq.items():
#     if val>k:
#       print(key)
# # 3. Remove all occurrences of an item from a list
# l3 = [1, 2, 2, 3, 6, 2, 9]
# item_remove=2
# l3=[x for x in l3 if x!=item_remove]
# print(l3)
# # 4. Create flat list from nested list
# nested = [[1, 2], [3, 4], [5, 6]]
# list= [x for sub in nested for x in sub]
# print(list)
# # 5. Interchange first and last elements of a list
# l5 = [10, 20, 30, 40, 50]
# l5[0], l5[-1] = l5[-1], l5[0]
# print(l5)
# # 6. Count and filter even and odd numbers from a list
# l6 = [1, 2, 3, 4, 5, 6]
# even=[]
# odd=[]
# for x in l6 :
#     if x % 2 == 0:
#         even.append(x)
#     else:
#         odd.append(x)
# print("Even numbers:", even, " Count:", len(even))
# print("Odd numbers:", odd, " Count:", len(odd))
# # 7. From a list of names return names which start with 'a' or 'A'
# names = ['Ammu', 'binu', 'Anu', 'Jacob', 'Arun']
# for n in names:
#     if n[0] == 'a' or n[0] == 'A':
#         print(n)
# # 8. From a list of names return names which contain character "a"
# names = ["Annie", "nitha", "Anu", "nimmy", "Arun"]
# for n in names:
#     if 'a' in n:
#          print(n)
# # 9. Create a list of unique elements from a list
# list1 = [1, 2, 2, 3, 4, 4, 5]
# unique = list(set(list1))
# print(unique)
#

