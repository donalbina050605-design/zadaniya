#1
#n = int(input("Введите целочисленное число"))
#s = str(n)
#k = int(s[-1]) + int(s[0])
#print(f"Сумма первой и последней цифры числа {n} равна", k)

#2
#print ("Все целые числа от 1 до 100")
#for i in range (1, 100+1):
#    print(i)

#3
#name = input("Введите ФИО: ")
#dream_country = input ("Введите страну, которую хотели бы посетить: ")
#fav_meal = input ("Введите любимое блюдо: ")
#phone_colour = input("Введите цвет телефона: ")
#book_name = input("Введите название любимой книги: ")

#with open('text.txt', 'w', encoding='utf-8') as f:
#    f.write(name + '\n')
#    f.write(dream_country + '\n')
#    f.write(fav_meal + '\n')
#    f.write(phone_colour + '\n')
#    f.write(book_name + '\n')

#with open('text.txt', 'r', encoding='utf-8') as f:
#    content = f.read()
#    print(content)

#5
#numbers = [1, 2, -3, 4, -5]
#positive_sum = sum(num for num in numbers if num > 0)
#print("Сумма положительных элементов:", positive_sum)

#6
input_string = 'abcdeabc'
output_string = ''.join(dict.fromkeys(input_string))
print("Строка без дублей:", output_string)