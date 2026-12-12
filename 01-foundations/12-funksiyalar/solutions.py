# ======================================== Topshiriqlar ========================================

# -------------------------------------- 1 --------------------------------------
# 1. "user_data" funksiyasini elon qilasizlar.
# Funksiyani 3 ta parametri bor (first_name, last_name, age).
# Input orqalik ism, familiya va yoshni kiritamiz.
# va bu bu qiymatlarni "user_data" funksiyasini chaqirib argumentlariga beramiz.
# "user_data" funksiyasi bu (first_name, last_name, age) o'zgaruvchilarni qiymatini

#   Ism: Alisher
#   Familiya: Olimov
#   Yosh: 27

# ko'rinishiga print qilib bersin.

def user_data(first_name, last_name, age):
    print(f'Ism: {first_name}\nFamiliya: {last_name}\nYosh: {age}')

first_name = input('Ism: ').strip().title()
last_name = input('Familiya: ').strip().title()
age = int(input('Yosh: ').strip())

print('===============')
user_data(first_name=first_name, last_name=last_name, age=age)



# -------------------------------------- 2 --------------------------------------
# 2. "find_max" funksiyasini elon qilasizlar.
# Funksiyani 3 ta parametri bor (a, b, c).
# Input orqalik 3 ta son kiritamiz.
# va bu sonlarni "find_max" funksiyasi chaqirib argumentlariga beramiz.
# "find_max" funksiyasini bu (a, b, c) o'zgaruvchilardan eng kattasini
# topib print qiladi.

def find_max(a, b, c):
    if a > b and a > c:
        print(f"{a} soni katta")
    elif b > a and b > c:
        print(f"{b} soni katta")
    elif c > a and c > b:
        print(f"{c} soni katta")   
    elif a == b and b == c:
        print(f"{a} = {b} = {c} uchala son teng")
    else:
        print(f"{a}, {b}, {c}")

a = int(input('a: ').strip())
b = int(input('b: ').strip())
c = int(input('c: ').strip())

find_max(a, b, c)


# -------------------------------------- 3 --------------------------------------
# 3. "find_letter_count" funksiyasini elon qilasizlar.
# Funksiyani 2 ta parametri bor (word, letter).
# Input orqalik so'z kiritamiz, keyin esa shu so'zda qidirmoqchi bolgan so'zimizni kiritamiz.
# va bu qiymatlarni "find_letter_count" funksiyasini chaqirib argumentlariga beramiz.
# "find_letter_count" funksiyasi bu (word, letter) o'garuvchilardan foydalanib
# "word" da "letter" nechi martda qatnashganini print qilsin.

#   "Programing" so'zida "r" dan 2 ta.

def find_letter_count(word, letter):
    count = 0

    for l in word:
        if l == letter:
            count += 1

    print('-'*30)
    print(f"'{word} so'zida '{letter}' harfi {count} marta qatnashgan.") 

word = input("So'z: ").strip().lower()
letter = input("Harf: ").strip().lower()

find_letter_count(word, letter)


# -------------------------------------- 4 --------------------------------------
# 4. "list_sum" funksiyasi elon qilasizlar.
# Funksiyani 1 ta pametrni bor (myList).
# "myList" funksiyasini chaqirib unda argumentini berasizlar.
# uni ichida esa myList elementlarini yig'indisini print qilasizlar.

#   Listning elementlar yig'indisi = 32

def list_sum(myList):
    sum = 0

    for item in my_list:
        sum += item

    return sum

my_list = [1,2,3,4,5]

result = list_sum(my_list)

print(f"Listning elementlar yig'indisi = {result}")

# -------------------------------------- 5 --------------------------------------
# 5. daraja(a, b) - bu funksiya a ni b darajasini print qilsin.

def daraja(a, b):
    print(f"{a} ning {b}-darajasi {a ** b}")

daraja(2, 5)

# -------------------------------------- 6 --------------------------------------
# 6. daraja4(a, b, c, d) - bu funksiya a ni b, c va d chi darajasini print qilsin.

def daraja(a, b, c, d):
    print(f"{a} ning {b}-darajasi {a ** b}")
    print(f"{a} ning {c}-darajasi {a ** c}")
    print(f"{a} ning {d}-darajasi {a ** d}")

daraja(2, 2, 3, 4)


# -------------------------------------- 7 --------------------------------------
# 7. digit_count_and_sum(word) - bu funksiya "word" ni ichidagi raqamni aniqlab ularni yig'indisini va nechtaligini print qilsin.

def digit_count_and_sum(word):
    count = 0
    sum = 0

    for letter in word:
        if letter.isdigit():
            count += 1
            sum += int(letter)

    print(f"So'z ichida {count}ta son bor. Sonlar yig'indisi: {sum}. ")

word = input("So'z: ").strip()

digit_count_and_sum(word)

# -------------------------------------- 8 --------------------------------------
# 8. add_right(a, b) - bu funksiya a sonini o'ng tomoniga b sonini birlashtirib qoysin va print qilsin.

def add_right(a, b):
    a = int(str(a) + str(b))
    print(a)

add_right(1, 2)


# -------------------------------------- 9 --------------------------------------
# 9. add_left(a, b) - bu funksiya a sonini chap tomoniga b sonini birlashtirib qoysin va print qilsin.

def add_right(a, b):
    a =  int(str(b) + str(a))
    print(a)

add_right(1, 2)


# -------------------------------------- 10 --------------------------------------
# 10. work_with_list(a) - bu funksiya a listdan eng kichik sonni topib list elementlariga 
# ko'paytirib qiymatini o'zgartiradi va listni print qilsin.

def work_with_list(a):
    min_number = a[0]
    new_list = []

    for num in a:
        if min_number > num:
            min_number = num

    for num in a:
        new_list.append(num * min_number)
    
    print(f"Min num: {min_number}. New List: {new_list}")

my_list = [5, 2, 3, 6]

work_with_list(my_list)


# -------------------------------------- 11 --------------------------------------
# 11. big_sales(sales) funksiyasini yarating. 
# sales bu dictionary:
# {
#   "yanvar": 12000,
#   "mart": 6000,
#   "aprel": 15000,
#   "sentabr": 9000,
#   "dekabr": 10000,
# }

# qaysi oyda eng ko'p sotuv bolgan bo'lganini return qilsin.

def big_sales(sales):
    max_sales = 0
    max_sales_month = None

    for key in sales.keys():
        if sales[key] > max_sales:
            max_sales = sales[key]
            max_sales_month = key

    return f"{max_sales_month}={max_sales}"

sales =  {
  "yanvar": 12000,
  "mart": 6000,
  "aprel": 15000,
  "sentabr": 9000,
  "dekabr": 10000,
}

result = big_sales(sales)

print(result)

# -------------------------------------- 12 --------------------------------------
# 12. min_max(numbers, max_num, min_num) max_num numbers ichigagi eng katta sonmi yoki yoqmi shuni aniqlang, 
# min_num numbers ichigagi eng kichik sonmi yoki yoqmi shuni aniqlang

def min_max(numbers, max_num, min_num):
    min = numbers[0]
    max = numbers[0]

    for num in numbers:
        if num > max:
            max = num
        elif num < min:
            min = num

    if min == min_num:
        print(f"{min_num} numbers ichidagi kichik son")

    if max == max_num:
        print(f"{max_num} numbers ichidagi kichik son")

numbers = [2,5,6,7]
min_num = 2
max_num = 7

min_max(numbers, max_num, min_num)



# -------------------------------------- 11 --------------------------------------
# 13. expensiveProduct(products) - funksiyadagi products - list.
# Unga products sifatida [
#   {
#     "name": "Iphone X",
#     "price": 600
#   },
#   {
#     "name": "Iphone 12",
#     "price": 1500
#   },
#   {
#     "name": "Samsung Note 9",
#     "price": 800
#   },
#   {
#     "name": "Samsung S10",
#     "price": 1100
#   },
# ] shunaqa qiymat beriladi.
# Eng qimmat telefon nomini print qilib bersin bu funksiya.

def expensiveProduct(products):
    max_price = 0
    max_product_idx = 0

    for idx in range(len(products)):
        if products[idx]['price'] > max_price:
            max_price = products[idx]['price']
            max_product_idx = idx

    print(f"Eng qimmat telefon - {products[max_product_idx]['name']} - Narxi: ${products[max_product_idx]['price']}")

products_list = [
  {
    "name": "Iphone X",
    "price": 600
  },
  {
    "name": "Iphone 12",
    "price": 1500
  },
  {
    "name": "Samsung Note 9",
    "price": 800
  },
  {
    "name": "Samsung S10",
    "price": 1100
  },
]

expensiveProduct(products_list)