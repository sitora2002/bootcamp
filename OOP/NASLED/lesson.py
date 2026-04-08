# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# person = Person('sitora', 23)
# print(person.name, person.age)
#
# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def start_engine(self):
#         return (f'{self.brand} {self.model} {self.year}')
# metod = Car('guchi', 23, 2016)
# print(metod.start_engine())
#
#  class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance
#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f'вы внесли{amount} нф счет, текущий баланс {self.balance}.')
#         else:
#             print('сумма должна быть положительной')
#     def withdraw(self, amount):
#         if amount > 0:
#             if amount <= self.balance:
#                 self.balance -= amount
#                 print(f'вы сняли {amount} со счета, текущий баланс {self.balance}.')
#             else:
