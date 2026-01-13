# Data types:
# a = 1
# print(type(a))
# b = 1.1
# print(type(b))
# c = 10j 
# print(type(c)) #complex
# d = "Faizan"
# print(type(d))
# e = True # or False
# print(type(e)) # boolean

#String Its take some extra space as all the sting value have some unicode like A have unicode 65
# f = "A"
# print(ord(f))  # 65
# and for opposite we use chr()

# g = 65
# print(chr(g))  # A

# so its mean all the char and number have some index by which we can easily find any perticular char or number
# String Indexing: like Faizan in this F->0 the first char is always starts with 0 and so on and -ve indx is start from behind and its -1
# h = "Python"
# print(h[0])
# print(h[-1])
# print(h[5], h[-1])
# print(h[100])  #IndexError: string index out of range

# now string slicing: like taking one peice from the whole cake
# syntax : a[start(by default start with 0):stop(by default it will end the whole string):steps(by default it will stat with 1)]
# i = "Again with python"
# print(i[0:5:1]) #Again
# print(i[::])  #Again with python

#Type conversion: and its two types i) implicit and ii) explicit tc
# i). Explicit tc: done by us
ex = 1
ex = str(ex)
print(type(ex)) #'str'
print(ex) #1

# ii). Implicit tc: done by python means it auto convert one data type to another data type
imp = 12 
print(12/4) # 3.0 as python already know we are dividing so the ans should be in float mean .(point)



# There some truthy and false values for boolean
# for false values: which is mainly 7 : 0, 0.0, "", [], (), {}
false = 0
print(bool(false)) # False
