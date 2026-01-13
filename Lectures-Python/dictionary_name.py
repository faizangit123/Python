student = {
  "Name" : '',
  "Class": "A",
  "Rol_number": 123
}

# dictionary_name which is a variable and it can be any thing like it can be student:

# print(student["Name"])
# # or 
# Name = "Name"
# print(student[Name])
# or more safe way is to use it with .get() and u can also give it some default value
# print(student.get("Name",))

# # update value
student["Rol_number"] = 23
# Add new key
student["city"] = "Delhi"
student["Name"] = "Arman"

# loop
for value in student:
  print( student[value])

# print(student)





