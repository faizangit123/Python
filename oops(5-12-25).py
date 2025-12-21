# NOTE: Every instance method must have self as the first parameter so it can access that particular object’s data.
# class Phone: 
#   def __init__(self, brand, price):
#     self.brand = brand         
#     self.price = price  
# phone = Phone("iPhone", 90000) 
# print(phone.brand, phone.price) 


# class Car:
#   def __init__(self, brand, color): 
#         self.brand = brand      # attribute         
#         self.color = color 
#   def drive(self):         
#       print(f"{self.brand} is driving...")
#       print(f"{self.color} is colour of your car")  
# # Object 
# car1 = Car("Tesla", "Red") 
# car1.drive() 
# print(car1.color, car1.brand)

# Attribute(instance and class):
# class Student:     
  # school = "ABC International School"   #NOTE: called class attribute like global variable
  # def __init__(self, name, age, school): 
  #       self.name = name                 #NOTE: called instance attributes like local variable    
  #       self.age = age
  #       self.school = school

# s1 = Student("Aman", 18) 
# s2 = Student("Riya", 17)
# s3 = Student("afjjjl", 12, "ajffjl") 
# print(s1.school, s2.school)
# print(s1.name, s2.name)
# print(s3.school, s3.school)


# 8-12-25-------------------------------------------------------------------------------

#NOTE: without init method means we are not using self keyword
# class Car:
#     brand = "Tesla"
#     color = "Red"

#     @staticmethod
#     def drive():
#         print(f"{Car.brand} is driving...")
#         print(f"{Car.color} is  the color of your car")

# Car.drive()
# print(Car.color, Car.brand)

# Methods: (instance, class and static methods)

# class Employee:     
#   company = "Google" 
  
#   # @classmethod   
#   # def change_company(cls, new_name):         
#   #     cls.company = new_name 

# # usage:
# print(Employee.company)
# Employee.change_company("Microsoft")
# print(Employee.company)

# emp = Employee()
# emp.change_company("Amazon")
# print(emp.company)

# ENCAPSULATION: (private attributes and methods)
# class ATM:
#     def __init__(self, balance):
#         self.__balance = balance  # private attribute
    
#     def get_balance(self, pin):
#         if pin == 1234:
#             return self.__balance
#         else:
#             return "Wrong PIN"

# atm = ATM(5000)
# print(atm.get_balance(1234))

# 9-12-25 -----------------------------------------------------------------------------------
#inheritance
# class Animal: 
#     def eat(self): 
#         print("Eating...") 
# class Dog(Animal):  
#     def bark(self):         
#         print("Barking...") 
# d = Dog() 
# d.eat() 
# d.bark() 

# B) Multi-level
# Puppy → Dog → Animal
# class Animal: 
#     def eat(self): 
#         print("Eating...") 
# class Dog(Animal):     
#     def bark(self): 
#         print("Barking...") 
# class Puppy(Dog):     
#     def cry(self):         
#         print("Crying...") 
# p = Puppy() 
# p.eat() 
# p.bark() 
# p.cry()

# C) Multiple
# Child class inherits from many parents.
# class Father: 
#     def skill1(self):         
#         print("Driving") 
# class Mother:     
#     def skill2(self):         
#         print("Cooking") 
# class Child(Father, Mother):     
#     pass 
# c = Child() 
# c.skill1() 
# c.skill2() 


 



