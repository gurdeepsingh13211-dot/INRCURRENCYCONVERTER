# from abc import ABC, abstractmethod

# class ATM(ABC):

#     @abstractmethod
#     def check_balance(self):
#         pass

#     @abstractmethod
#     def deposit(self, amount):
#         pass

#     @abstractmethod
#     def withdraw(self, amount):
#         pass


# class MyATM(ATM):
#     def __init__(self, balance=0):
#         self._balance = balance   # hidden data (encapsulation)

#     def check_balance(self):
#         print("Your Balance is:", self._balance)

#     def deposit(self, amount):
#         if amount > 0:
#             self._balance += amount
#             print("Amount Deposited:", amount)
#         else:
#             print("Invalid amount")

#     def withdraw(self, amount):
#         if amount <= self._balance:
#             self._balance -= amount
#             print("Please collect your cash:", amount)
#         else:
            # print("Insufficient balance")


# atm = MyATM(70000)

# while True:
#     print("\n------ ATM MENU ------")
#     print("1. Check Balance")
#     print("2. Deposit")
#     print("3. Withdraw")
#     print("4. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         atm.check_balance()

#     elif choice == "2":
#         amt = int(input("Enter deposit amount: "))
#         atm.deposit(amt)
#         atm.check_balance()

#     elif choice == "3":
#         amt = int(input("Enter withdraw amount: "))
#         atm.withdraw(amt)
#         atm.check_balance()

#     elif choice == "4":
#         print("Thank you for using ATM")
#         break

#     else:
#         print("Invalid choice")
#         import re
# email=input("ENTER EMAIL : ")
# password = input("ENTER PASSWORD : ")
# phone_number = input("ENTER PHONE NUMBER : ")
# # def emil_valid():





# # Regex patterns
# email_regex = r'^[\w\.-]+@[\w\.-_]+\.\w+$'
# phone_regex = r'^[6-9]\d{9}$'
# password_regex = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'

# # Email validation
# if re.match(email_regex, email):
#     print(" Email is valid")
# else:
#     print(" Invalid Email")

# # Phone validation
# if re.match(phone_regex, phone_number):
#     print("Phone number is valid")
# else:
#     print(" Invalid Phone number")

# # Password validation
# if re.match(password_regex, password):
#     print(" Password is strong")
# else:
#     print(" Weak Password")


# import re


# def emil_valid():
#     try:
#         email=input("ENTER EMAIL : ")
#         email_regex = r'^[\w\.-]+@[\w\.-_]+\.\w+$'
#         if re.match(email_regex, email):
#             print(" Email is valid")
#         else:
#             raise ValueError(" Invalid Email \n-------PLESE TRY AGAIN-------")
#     except ValueError as v:
#         print(v)

# def password_valid():
#     try: 
#         password = input("ENTER PASSWORD : ")
#         password_regex = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
#         if re.match(password_regex,password):
#             print(" Strong Password ")
#         else:
#             raise ValueError (" Weak Password \n-------PLESE TRY AGAIN-------")
#     except ValueError as v:
#         print(v)
    
# def phone_valid():
#     try:
#         phone_number = input("ENTER INDIAN MOBILE  NUMBER : ")
#         phone_regex = r'^[6-9]\d{9}$'        
#         if re.match( phone_regex, phone_number):
#             print("Phone number is valid")
#         else:
#             raise ValueError(" Invalid Phone number \n-------PLESE TRY AGAIN-------")
#     except ValueError as v:
#         print(v)


# while True:
#     print("---------VALID MENU ---------")
#     print("1. Check Email")
#     print("2. check valid  password")
#     print("3. check mobile number ")
#     choice= input("-------ENTER YOUR CHOICE------- : ")
#     if choice == "1":
        
#         emil_valid()
#     elif choice == "2":
        
#         password_valid()
#     elif choice == "3":
        
#         phone_valid()
#     else:
#         print("INVALID CHOICE!!")
#     print()
#     print()
# #     print()
# from datetime import datetime

# dt = datetime.now()

# print(dt.weekday())   # 0=Monday
# print(dt.strftime("%A"))  # Monday

# from datetime import datetime, timezone

# now_utc = datetime.now(timezone.utc)
# print(now_utc)
# from datetime import datetime

# dt = datetime.now()

# print(dt.weekday())   # 0=Monday
# print(dt.strftime("%A"))  # Monday

# from datetime import datetime, timezone, timedelta

# utc_time = datetime.now(timezone.utc)
# ist_time = utc_time + timedelta(hours=5, minutes=30)

# print("UTC:", utc_time)
# print("IST:", ist_time)


# Write a program that prints the date of
#  every first day of each month for the next 3 years starting from today.
# from datetime import datetime, timezone, timedelta,date
# import calendar
# current_year = date.today().year
# for  year in range(current_year,current_year+3):
#     for month in range(1,13):
#         firstt_date = date(year,month,15)#+timedelta(days=15)
#         day_ka_name = calendar.day_name[firstt_date.weekday()]
#         print(firstt_date,"-->",day_ka_name)
#     print("-"*30)

