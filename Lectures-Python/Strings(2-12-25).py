# s = "hello"
# s[0]= 'h'

# negitive indexing
# s = 'hello'
# print(s[0])
# print(s[-1])

# syntax for string slicing: string[start:end:step]
# s = "python"
# print(s[0:3])      pyt
# print(s[:4])       pyth
# print(s[2:])       thon
# print(s[::-1])     reverse

# A) case conversion methods
# s = 'hello world'
# print(s.upper())
# print(s.title())
# print(s.lower())
# print(s.capitalize())
# print(s.swapcase())

# B) searching and finding methods

# s = "banana"
# print(s.find("na"))
# print(s.find("n"))
# print(s.index())
# print(s.startswith("ba"))
# print(s.count("a"))
# print(s.endswith())

# c) modifying/replacing methods

# s= "     hello    "
# print(s.strip())
# print(s.lstrip())
# print(s.rsplit())
# print(s.rstrip())

# text = "I Love Java"
# print(text.replace("Java", "Python"))  # replace(old, new)


# D) splitting and joining
#  split() breaks string into list

# s = "a,b,c"
# print(s.split(","))

# join() joins list into string

# lst = ['a','b','c']
# print("-".join(lst))

# E) Utility methods
# s = "hello"
# print(len(s))
# print(s.isalnum())
# print(s.isalpha())
# print(s.isdigit())

# 1) f-strings
# name = "akshat"
# age = 21
# print(f"My sir name is {name} and hes {age} years old")

# 2) format()
print("name: {}, age: {}".format("Akshat",21))

# 3) %formatting
print("Age is %d" %21)

# string immutability
# string do not change memory location when modified
s = "hello"
print(id(s))
s = s + "world"
print(id(s))


print("apple"<"banana")

for char in "Python":
  print(char)
  
s = "Pyhton"
print(s[::-1])

s = "madam"
print(s == s[::-1])