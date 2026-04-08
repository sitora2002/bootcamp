# student = {
#     'last_name': 'abdumanonova',
#     'first_name': 'sitora'
#
# }
# print(student)
from itertools import count
from os import mkdir

from click import command


#1
# teachers = {
#     'учитель 1':20,
#     'учитель 2':15,
#     'учитель 3':18,
#     'учитель 4':22,
#     'учитель 5': 10
# }
#
# for teachers, student in teachers.items():
#     print(teachers)
#


# #3
# x = float(input())
# y = float(input())
# day = 1
# while  x < y:
#     x *=1.1
#     day += 1


#4
# while True:
#     p = input('введите пароль')
#     if len(p) < 8:
#         print('пароль короткий')
#     if 'abs' in p or '123' in p:
#         print('нельзя повторять!')
#         continue
#     elif p.isalpha():
#         print('не хватает цифр и символов')
#         continue
#     elif p.isdigit():
#         print('не хватает буквы и символы')
#         continue
#     elif p.isalnum():
#         print('не хватает цифры и буквы')
#         continue
#     elif p.upper() == p.lower():
#         print('не хватает цифры и буквы')
#         continue
#     else:
#         a = 0
#         l = False
#         while a < len(p):
#             if p[a].isdigit():
#                 l = True
#                 break
#             a += 1
#             if not l:
#                 print('не хватает цифр')
#                 continue
#             print('надежный пароль')
#             break

#5
# x = int(input('число'))
# c = int(input('цифра'))
# print(x+c)
# print(x-c)
# print(x*c)
# print(x//c)

# #6
# int = целые числа
# float = числа с плавоющей числой
# str = строка
# list = список
# tuple = кортеж
# range = диопозон
# dict = словарь
# set = множество

#8

# c = ('белый','черный','серый')
# print('кортеж:',c)
# num = {1,2,3,4}
# print('множество:',num)
# d = {
#     'name':'sitora',
#     'age':24,
#     'city': 'bishkek'
#
# }
# print('словарь:',d)
#
# l = [1,2,3,4,5,6]
# print('список:',l)

#9
# touch = ('создать файл')
# rm - rf = ('удaлить папку')
# mkdir = ('создать папку')
# ls = ('список файлов и папок')
# cd = ('перейти в папку')
# mv = ('перемещать файлы и переименовать')


#10 #цикл
# x = 0
# while x < 5:
#     print(x)
#     x += 1
# #for
# for i in range(5):
#     print(i)

# #11
# d = input('введите слово')
# a = 'start'
# if d==a:
#     print('привет алия')












a = 10
b = 15
w = 20
for i in range(a):
    try:
        print(w / i )
    except ZeroDivisionError:
        print('деление на ноль')
        continue
    try:
        if a > int ('5'):
            print('a > 5 ')
    except ValueError:
        print('ошибка')





