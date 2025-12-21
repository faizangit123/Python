# text = "hello"
# print(text[::-1])
# twoDimension=[1,3,2],[0,4,5],[9,7,6]
#  for i in twoDimension:
#   for j in i:
#     print(j, end="")
#   print("")

# print(twoDimension[0][1])

# ---------------------------------------------------------

# squares=[x for x in range(1,6)]   #alone
# print(squares)   

# -----------------------------------------------------
# squares=[x*x for x in range(1,6)]
# print(squares)

# -----------------------------------------------------
# list=[1,2,2,3,4,5,5,6,6,6]
# unique_list= set(list)
# print(unique_list)

# ------------------------------------------------------
# student = {
#   "name":"Rahul",
#   "age":21,
#   "marks":88
# }
# print(student)
# print(student["name"])
# student['grade']='A'
# student['age']='18'
# print(student)
# del student['age']

# ------------------------------------------------------
# dictonary = {
#   "book":"author"
# }
# print(dictonary)

# -----------------------------------------------------
# employee = {
#   "name":"aman",
#   "id":"123",
#   "salary":"50000"
# }
# print(employee)
# employee["department"]="HR"
# print(employee)
# employee["salary"]="100000"
# print(employee)
# del employee["id"]
# print(employee)


# print(employee.get(name))
# print(employee.items())
# print(employee.keys)

# employee.update({"name":"kumar"})
# print(employee)

# -----------------------------------------------------------------------
# nested dictionary
student = {
  "101":{"name":"Ravi","marks":85},
  "102":{"name":"Priya","marks":90}
}
print(student["102"]["name"])

keys = ["fruit","price"]
values = ["apple",120]
fruit_info = dict(zip(keys,values))
print(fruit_info)

cube={x:x**x for x in range(1,6)}
print(cube)

items = ["pen", 'book','pen','pencil','book']
unique_items = list(dict.fromkeys(items))
print(unique_items)

