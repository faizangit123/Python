# for variable in sequence:
#     code
# Sequence =
#  list
#  string
#  tuple
#  range
#  dictionary

# # Only stop
# for i in range(5):
#   print('hello')
  
# # start & stop
# for i in range(2, 6):
#     print(i)

# # start, stop, step
# for i in range(1, 10, 2):
#     print(i)

# # LIST
# students = ["A", "R", "B"]
# for name in students:
#     print(name)
    
# # STRING
# name = "Python"
# for ch in name:
#     print(ch)

# DICTIONARY
student = {
    "name": "Arman",
    "age": 20,
    "marks": 85
}
# for key in student:
#     print(key) 

# for key in student:
#   print(key,":", student[key])
  
# for value in student.values():
#     print(value)
    
# Loop key + value:
# for key, value in student.items():
#     print(key, ":", value)

# break
# for i in range(0,12,2):
#   if i == 6:
#     break
#   print(i)
  
# continue  
# for i in range(1,5,1):
#   if i ==3:
#     continue
#   print(i)
  
# WHILE LOOP
# while condition:
#     code

# i = 1
# while i<=10:
#   print(i)
#   i+=1

# Add attempt counter:
# attempts = 0
# password  = ""

# while password  != "1234":
#   password = input("Enter your password : ")
#   attempts +=1
#   if password == "1234":
#     print('Access granted')
#     break
#   else:
#     print('Access NOT granted')
  
# print("Total attempts:", attempts)


for i in range(2):
  for j in range(3):
    print(i,j)
    
for classroom in range(3):
    for student in range(2):
        print("Class", classroom, "Student", student)
