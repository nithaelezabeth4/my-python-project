# 1. Remove a character from string
text= "good morning"
character = "o"
final = ""
i = 0
while i < len(text):
    if text[i] != character:
        final += text[i]
    i += 1
print("After removing",character,":",final)
# ----------------------------------------------------

# 2. Unique characters from string
word = "nitha"
unique = ""
k = 0
while k < len(word):
    if word[k] not in unique:
        unique+= word[k]
    k += 1
print("Unique characters are:", unique)

# --------------------------------------------------------
# 3. Repeated characters from string
text = "pythonprogramming"
repeated = ""
for i in text:
    if text.count(i) > 1 and i not in repeated:
        repeated += i
print("Repeated characters are:", repeated)

# ----------------------------------------------
# 4. Count vowels
sentence = "ilovepython"
vowels = "aeiou"
count = 0
for char in sentence:
    if char in vowels:
        count += 1
print("Number of vowels:", count)
# ------------------------------------------------

# 5. Print vowels only
data = "ilovepython"
vowels = "aeiou"
print("Vowels in string:", end=" ")
for char in data:
    if char in vowels:
        print(char, end="")
print()
# -------------------------------------------------------
# 6. Check first character
c = input("Enter a string: ")
if c[0].isdigit():
    print("String starts with digit")
elif c[0].isalpha():
    print("String starts with alphabet")
else:
    print("String starts with symbol")

# -------------------------------------------------------
# 7. Index positions of character
string = input("Enter a string: ")
check_char = input("Enter a character to check: ")
indexes = ""

for i in range(len(string)):
    if string[i] == check_char:
        indexes += str(i) + " "

if indexes:
    print("The character", check_char, "is found at positions:", indexes)
else:
    print("The character", check_char, "is not found in the string.")

# ---------------------------------------------------
# 8. Characters with frequency greater than k
text = input("Enter a string: ")
k = int(input("Enter frequency value k: "))
result = ""

for ch in text:
    count = text.count(ch)
    if count > k and ch not in result:
        result += ch + " "

if result:
    print("Characters with frequency greater than", k, ":", result)
else:
    print("No character found with frequency greater than", k)