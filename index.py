#
# #age=20
# #eight=5.4
# #age=int(input("enter your age"))
# #name=input("enter your name")
# #print("i am {} years old and {} cm tall".format(age,height))
# #print(f"i am {age}years old and {height}cm tall and my name is {name} ")
# #print(type(height))
# #this is comment bro
# """
# this is also comment but multiline
#
# """
# #print("k xa ho \"ram\"
# #num1=5
# #num2=10
# #print(f"addition:{num1+num2}")
# #print(f"subtraction:{num1-num2}")
# #print(f"division:{num1/num2}")
# #print(f"modulus:{num1%num2}")# remender
# #print(f"floor division:{num1//num2}")
# #print(f"power:{num1**num2}")#5*5*5*5*5*5*5*5*5*5
# #num1 +=5
# #print(num1)
# #age=int(input("Enter your age:"))
# #name=input("Enter your name:")
# #print(f"your name is {name} and your age is {age}")
#
# #age=int(input("enter your age "))
# #if (age>=18):
#  #   print("you can vote")
# #else:
#  #   print("you can't vote")
#
# #percentage=float(input("Enter your percentage:"))
# #if percentage <40:
#  #   print("you are fail")
# #elif  40<=percentage <=49:
#  #   print("you have got 3rd dev")
# #elif 50<=percentage<=65:
#  #   print("you have got 2nd div")
# #elif 65<=percentage<=79:
#  #   print("you have got 1st div")
# #else:
#  #   print("you have got distinction")
#
# #for i in range(2,22,2):
#  #   print(i)
# #for i in range(1,22,2):
#     #print(i)
#
# #student=["ram","hari","ram","shyam","krishna"]
# #names=set(student)
# #names=list(names)
# #print(type(names))
# #print(names)
# #student={}
# #for i in range(0,3):
#  #   name=input(f"enter your name")
#   #  grade=input("enter your grade")
#    # student[name]=grade
#     #print(student)
#
# #number=int(input("Enter a number:"))
# #rint(f"the multiplication of {number} is ")
# #for i in range(1,11):
#   #  print(f"{number}*{i} = {number*i} ")
#
# #
# # def cubenumber(n):
# #     return n**3
# #
# # number=int(input("Enter a number: "))
# # print(cubenumber(number))
# #
# # cubenumber=lambda n: n**3
# # number=int(input("Enter a number: "))
# # print(cubenumber(number))
# #
# def add(a,b):
#     add=a+b
#     print(f"adding {a} and {b} to {add}")
#
# def sub(a,b):
#     sub=a-b
#     print(f"subtracting {a} and {b} to {sub}")
#
# def mul(a,b):
#     mul=a*b
#     print(f"multiplying {a} and {b} to {mul}")
#
# def div(a,b):
#     div=a/b
#     print(f"dividing {a} and {b} to {div}")
#
# while True:
#     print("1. add\n")
#     print("2. subtract\n")
#     print("3. multiply\n")
#     print("4. divide\n")
#     print("5. exit\n")
#
#     choose = int(input("choose your option: "))
#     if choose == 5:
#          break
#     number1 = int(input("enter your number 1: "))
#     number2 = int(input("enter your number 2: "))
#
#     if choose == 1:
#         add(number1,number2)
#
#     elif choose == 2:
#         sub(number1,number2)
#
#     elif choose == 3:
#         mul(number1,number2)
#
#     elif choose == 4:
#         div(number1,number2)
#
#
#     else:
#         print("invalid choice")
#
# import csv
# import json
#
# computer_employee=[]
# with open("employee.csv","r") as file:
#     csv_reader = csv.DictReader(file)
#     for row in csv_reader:
#         if row["department"].strip().lower()=="computer":
#             computer_employee.append(row)
#
# with open("summary.json","w") as jsonfile:
#     json.dump(computer_employee,jsonfile, indent=4)
#
# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def display_info(self):
#         print(f"brand: {self.brand}, model:{self.model}, year:{self.year}")
# car1= Car("toyota", 2006, 2025)
# car1.display_info()
# car2=Car("BMW", 2000, 20050)
# car2.display_info()
# car2.brand="deepal"
# car2.display_info()

# class Animal:
#     def __init__(self,type,breed):
#         self.type = type
#         self.breed = breed
#     def display_info(self,type,breed):
#         print(f"type={type}:, breed={breed}")
#
#
# class Dog(Animal):
#     def __init__(self,name,age):
#         super().__init__(name,age)
#
#
# class Cat(Animal):
#     def __init__(self,name,age):
#
#
#         super().__init__(name,age)


#yesterdays
#
# try:
#     with open("saroj","r") as x:
#         print(x.read())
# except FileNotFoundError:
#      print("File not found")
#
# shopping_cart = []
# for i in range(5):
#     item = input(f"{i}: input item:")
#     shopping_cart.append(item)
# try:
#     index= int(input("enter the index of your choice:"))
#     print(f"the item is {shopping_cart[index]}")
# except ValueError:
#     print("the index should be integer")
# except IndexError:
#     print("you did not enter a valid index")
#
# class InsufficientFundError(Exception):
#     def __init__(self, withdraw):
#         self.withdraw=withdraw
#         super().__init__(f"Insufficient balance{withdraw} your withdraw is greater than balance")
# try:
#     balance= 1000
#     withdraw = float(input("Enter the amount you want to withdraw: "))
#     if withdraw > balance:
#         raise InsufficientFundError(withdraw)
#     else:
#         balance = balance - withdraw
#         print(f"transaction successful remaining balance ={balance}")
# finally:
#     print("Thank you ")

#
# import sqlite3
#
# from pip._internal import models
#
# conn = sqlite3.connect('Teacher.db')
# cursor = conn.cursor()
# cursor.execute('''
# CREATE TABLE teacher (
# id INTEGER PRIMARY KEY,
# name TEXT,
# age INTEGER,
# grades TEXT
# )
# ''')
# cursor.execute("INSERT INTO teacher (name, age, grades) VALUES (?, ?, ?)",("Saroj",20,"1st",))
# conn.commit()
# cursor.execute("SELECT * FROM teacher")
# rows = cursor.fetchall()
# for row in rows:
#     print(row)
# cursor.close()
# conn.close()
#
# class user(models.Model):
#     id= models.IntegerField