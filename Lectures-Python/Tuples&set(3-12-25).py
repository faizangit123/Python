# tuple syntax:
# A tuple is an ordered, immutable collection of items. It is similar to a list, but with one major difference:
# Tuples cannot be changed after creation.
 
t = (1,)
print(t)

t = (1,2,3) 
print(t[0])


t = (10, "hello", 5.5, [1,2], (3,4)) 
print(t)

# ---------------------------------------------------------------------------
# Set in Python : A set is an unordered, mutable, collection of unique items
s = {1, 2, 2, 3, 3} 
print(s)      

# Set from a list
s = set([1,2,3,3]) 
print(s)


# Direct indexing is not possible. so use loop
s = {1, 2, 2, 3, 3} 
for i in s:     
  print(i) 
  
# add()
s = {1,2,3} 
s.add(4) 
print(s)

# update()
# Adds multiple elements.
s = {1,2,3} 
s.update([5,6,7]) 
print(s)


# remove() → throws error if value not found
s = {1,2,3} 
s.remove(2)   # works 
# s.remove(5)   # ❌ KeyError 
print(s)

s = {1,2,3} 
val = s.pop()
print(s)

s = {1,2,3}
s.clear() 
print(s)

# Union (OR) → combines both sets
# Syntax:
# set1 | set2 
# set1.union(set2) 
# Example:
a = {1,2,3} 
b = {3,4,5} 
res=a.union(b) # {1,2,3,4,5} 
print(res)

# Intersection (AND) → common elements
# Syntax:
# set1 & set2 
# set1.intersection(set2)
a = {1,2,3} 
b = {3,4,5} 
res=a.intersection(b)
print(res)


# Difference → items in A not in B
# Syntax:
# set1 - set2 
# set1.difference(set2) 
a = {1,2,3} 
b = {3,4,5} 
res=a.difference(b)
print(res)

# Symmetric Difference → items NOT common

a = {1,2,3} 
b = {3,4,5} 
res=a.symmetric_difference(b)
print(res)

# Set Comparison Operations

# Subset
a = {1,2,3} 
b = {3,4,5} 
res= a.issubset(b)   # a <= b 
print(res)
# Superset
a = {1,2,3} 
b = {3,4,5} 
res=a.issuperset(b)     # a >= b 
print(res)
# Disjoint (no common elements)
a = {1,2,3} 
b = {3,4,5} 
res = a.isdisjoint(b) 
print(res)

a = {1,2,3}
a = b
print(a)