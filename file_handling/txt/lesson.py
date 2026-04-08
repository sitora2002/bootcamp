from pygments.lexer import words

# name = 'абдуманонова ситора абдразаковна'
# with open('name.txt', 'w', encoding='utf-8') as file:
#     file.write(name)
#     print('данные записаны в файл name.txt')

#1
# words  = ['apple', 'banana', 'orange', 'kivi']
# with open('words.txt','w', encoding='utf-8') as file:
#     for word in words:
#         file.write(word + '\n')
#     print('колличество строк 4')

#2

main =  open ('words.txt','w', encoding='utf-8')
main.write('абдуманонова ситора ')
tax = open ('words.txt','r', encoding='utf-8')
print(tax.read(9))