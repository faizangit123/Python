print("Welcome to the student record manager")
n=int(input("How many students u want to enter intitally:-"))
for i in range(n):
  userInput=input(f"Enter student {i+1} name:")
  students.append(userInput)
print("student list",students)

while True:
  print("1. add a student(append)")
  print("2. insert a student at a position")
  print("3. Remove a student by name")
  print("4. Pop last student")
  print("5. update student name")
  print("6. Find the number of studets (length)")
  print("7. Sort the students")
  print("8. reverse the list")
  print("9. find the index of the student")
  print("10. count occurrence of a name")
  print("11. copy list")
  print("12. merge with another class (extend)")
  print("13. clear list")
  print("14. Show student list")
  print("15. exit")
  choice = int(input("enter your choice:-"))
  if choice==1:
    name = input("Enter new student name:-")
    students.append(name)
    print("students after adding new students:",students)
  if choice==2:
    name=input("enter student name")
    position= int(input("enter at which position u want to add the above students:"))
    students.insert(position,name)
    print("students after adding new students:",students)
  if choice==3:
    name=input("enter student name u want to remove from the list:")
    students.remove(name)
    print("the given student is removed:", students)
  if choice==4:
    students.pop()
    print("last student is removed:", students)
  if choice==5:
    position=int(input("enter the position:"))
    name=input("enter new name:")
    students[position]=name
    print("student after adding new student:", students)
  if choice==6:
    print("Number of students are:- ",len(students))
  if choice==7:
    students.sort()
    print("list sorted:", students)
  if choice==8:
    students.reverse()
    print("list reversed:", students)
  if choice==9:
    name = input("enter the student name whoes index u want:")
    print(students.index(name))
  if choice==10:
    name=input("enter the name u want to know how many times it occurs:")
    print("count is", students.count(name))
  if choice==11:
    copy_list=students.copy()
    print("here is the copied list:",copy_list) 
  if choice==12:
    new_student=[]
    value=int(input("enter how many number you want in second class:"))
    for i in range(value):
      name=input("enter student name:")
      new_student.append(name)
    new_student.extend(students)
    print("extended classes:", new_student)
  if choice==13:
    students.clear()
    print("The list is clear:",students)
  if choice==14:
    print(students)        
  if choice==15:
    break
    