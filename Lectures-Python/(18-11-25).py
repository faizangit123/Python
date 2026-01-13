
# age = 20
# has_document = True
# if age >= 18:
#     if has_document:
#         print("You are allowed to enter.")
#     else:
#         print("You need a valid document to enter.")
# else:
#     print("You are not allowed to enter.")

# -----------------------------------------------------
# balance = 10000
# withdraw_amount = 30000
# pin_correct = True
# if pin_correct:
#   if balance >= withdraw_amount:
#        print("take your cash Rs.3000")
#   else:  
#        print("Insufficient balance.")   
# else:
#    print("Incorrect PIN.")

# -----------------------------------------------------
# age = int(input("Enter student's age: "))
# marks = int(input("Enter student's marks: "))
# if int(age) < 25:
#   if marks > 85:
#     print("Eligible for scholarship.")
#   elif age < 25 and marks <= 85:
#     print("Eligible but not for scholarship.")
# else:
#   print("Not eligible.")

# ------------------------------------------------------
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#   if num % 5 == 0:
#     print("The number is even and divisible by 5.")
#   else:
#     print("The number is even but not divisible by 5.")
# else:
#   print("The number is odd.")

# ------------------------------------------------------
# loops: 19-11-25

# for i in range(4,44,4):   range(start,stop,step)
#   print(i)

# -------------------------------------------------------
# count = 0
# while count <=5:
#   print(count)
#   count +=1

# -------------------------------------------------------
# student = 5
# for i in range(1, student + 1):
#   print("Marking attendance for Roll No:",i)

# -------------------------------------------------------
# for i in range(10,0,-1):
#   print(i)

# -------------------------------------------------------
# count = 0
# num = 1
# while count < 10:
#   print(num)
#   num += 2
#   count += 1
# -------------------------------------------------------
# count = 0
# num = 1
# while count < 10:
#   if num %2 !=0:
#     print(num)
#     count +=1
#   num +=1

# -------------------------------------------------------
# num = int(input("Enter a number: "))
# for i in range(1,11):
#      print(num*i)

# -------------------------------------------------------
# for i in range(1,10):
#   if i == 5:
#      break
#   print(i)
  
# for i in range(1,10):
#   if i == 5:
#     continue
#   print(i)


# practice: 21-10-25------------------------------------------

# Print numbers 1 to 50 using a for loop

# for i in range(1, 51):
#   print(i)
  
# Print even numbers from 1 to 100.

# for i in range(2, 101, 2):
#   print(i)

# Find the sum of the first 100 natural numbers using a loop.

# sum = 0
# for i in range(1, 101):
#   sum +=1
#   print(sum)
  
# Print each character of a string

# text = "Python"
# for char in text:
#   print(char)
  
# Count digits in a number

# num = 34348408
# count = 0
# while num > 0:
#   count += 1
#   num //=10
# print(count)
  
# Print the multiplication table of any number (e.g., input from user).

# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

# Reverse a number using a loop.

# num =1234567
# rev = 0
# while num > 0:
#   digit = num % 10
#   rev = rev * 10 + digit
#   num //=10
# print(rev)
  
# -------------------------------------------

# count how many vowels are there in a string

# text = input("Enter a sting:")
# vowels = "aeiouAEIOU"
# for char in text:
#   if char in vowels:
# print(char)
    
# print the squares of numbers from 1 to 10

# for i in range(1, 11):
#   print(i**2)
  
# find the factorial of a number using a loop

# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print(fact)
  
# find the largest number in a list using a loop

# num = [10, 12, 5, 50, 2, 99]
# largest = num[0]
# for i in num:
#   if i > largest:
#     largest = i
# print(largest)    

# print element of a list

# list=["faizan", "rohit", "mohit"]
# for i in list:
#   print(i)

# sting reverse ---------------------------------------------------
# text = input("enter a sting:")
# rev= ''
# for char in text:
#   rev = char + rev
# print(rev)

# text = input("Eneter a text: ")
# maxlength=len(text)
# temp=''
# for i in range(maxlength-1,0-1,-1):         
#   temp+=text[i]
# print(temp) 

