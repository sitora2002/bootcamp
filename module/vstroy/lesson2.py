from random import randint

# total = 0
# popytki = []
# n = randint(1,20)
# while True:
#     user = int(input("Enter a number: "))
#     if user == n :
#         print('поздровляю вы угадали число')
#     elif user >= n - 2  and user <= n + 2:
#         print('тепло')
#     else:
#         print('холодно')
#         total = total + user
#         popytki.append(user)

from random import choice, randint
#1
# import random
# secret = random.randint(1, 10)
# for attempt in range(1,4):
#     guess = int(input(f'попытка{attempt}' 'угадай число от 1 до 10:'))
#     if guess == secret:
#         print('поздровляю ты угадал')
#         break
#     else:
#         print('не верно')
# else:
#     print(f'тф проиграл загаданное число было:{secret}')




#2
# import random
# password = ""
# for i in range(5):
#     password+=str(randint(0,9))
# print('ваш пароль', password)

#3
# import random
# money = 100
# while money > 0:
#     print(f'\n у тебя{money} монет.')
#     gyess = int(input('угадай число (1 или 2 ):'))
#     number = random.randint(1, 2)
#     if gyess == number:
#         money += 20
#         print('ты выиграл 20 монет')
#     else:
#         money += 10
#         print('ты выиграл 10 монет')
# print('\n игра окончена у тебя закончились деньги')

#4
# import random
# players = ['ali','mira','dana','bek']
# winner = random.choice(players)
# print('следующий игрок:', winner)

#5
# import random
# nums = [1,2,3,4,5,6,7,8,9]
# random.shuffle(nums)
# print(nums)


