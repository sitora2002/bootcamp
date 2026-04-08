# import datetime
# from datetime import datetime, time, date, timedelta
# s = datetime(2002, 5, 22)
# print(s)

# 1
# from datetime import date
# birth = date(2002, 5, 22)
# print(birth)
# from datetime import datetime, date
# def calculate_age_from_string(birth_date_str, date_format='%Y - %m- %d'):
#     birth_date = (datetime.strptime(birth_date_str,date_format).date())
#     return birth - birth_date

#2
# from datetime import datetime, datetime
# s =  (datetime(2016, 6, 15))
# w = (datetime(2016, 10, 11))
# a = w - s
# print(a.days)

#3


#4
# from datetime import datetime
# today = datetime.today()
# day = today.weekday() if today.weekday() != 0 else 7
# print('следующий понедельник будет через 7 дней')

# #5
# from datetime import datetime, timedelta, date
# today = datetime.today()
# x = date(2026, 4, 1)
# year = today.year + 1
# month = 1 if today.month == 1 else today.month +1
# q = date(2026, 4, 1)
# first_day = datetime(year=2026, month=month, day=1)
# monday = first_day.replace(day=1)
# print( ' в следующем месяце 4 понедельника')

#6
# from datetime import datetime, timedelta, date
# today = datetime.today()
# e = datetime(2026, 4, 1)
# year = today.year + (today.month // 12)            (не окончено)
# month = today.month - (today.month % 12 +1)
# d = datetime(2026, 4, 1)
# first_day = date(year, month, 1)
# p = date(2026, 4, 6)

# 7
# from datetime import datetime, date
# birthdays = [
#     {'name': 'aliya', 'date': 1990-3-2},
#     {'name': 'ivan', 'date': 1985- 7- 15},
#     {'name': ' mariya', 'date': 1992- 12- 10}
# ]
# def chek_birthday(birthday):                               не окончено
#     today = date.today()
#     today_month_day = (today.month, today.day)
#     found_birthday = False
#     for person in birthdays:
#         year, month, day = map(int, person ['date'].split('-'))
#         if (month, day) == today_month_day:
#             print(f'сегодня день рождение у {person["name"]}')


#8




