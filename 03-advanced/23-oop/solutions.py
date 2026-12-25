# -------------------------------- 1 --------------------------------
# "Oson1" nomli klass elon qiling. Bu klassda "a" integer o'zgaruvchi bor.
# output_a() - bu funksiya klassdagi "a" ni qiymatini print qilsin.

class Oson1:
    def __init__(self, a):
        self.a = a

    def output_a(self):
        print(f"a = {self.a}")

oson1 = Oson1(10)
oson1.output_a()



# -------------------------------- 2 --------------------------------
# "Oson2" nomli klass elon qililar. Bu klassda "a" va "b" integer o'zgaruvchilari bor.
# summa() - bu funksiya klassdagi "a" va "b" ni yig'indisini print qilsin.

class Oson2:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def summa(self):
        print(f"a + b = {self.a + self.b}")

oson2 = Oson2(10, 20)
oson2.summa()



# -------------------------------- 3 --------------------------------
# "Oson3" nomli klass elon qililar. Bu klassda "a" integer o'zgaruvchisi bor.
# plus_minus() - bu funksiya klassdagi "a" ni musbat yoki manfiy ekanligini print qilsin.

class Oson3:
    def __init__(self, a):
        self.a = a
    
    def plus_minus(self):
        if self.a >= 0:
            print("a musbat son.")
        else:
            print("a manfiy son.")

oson3 = Oson3(-10)
oson3.plus_minus()


# -------------------------------- 4 --------------------------------
# "Oson4" nomli klass elon qililar. Bu klassda "a" integer o'zgaruvchi bor.
# odd_even() - bu funksiya klassdagi "a" ni toq yoki juft ekanligini print qilib bersin.

class Oson4:
    def __init__(self, a):
        self.a = a

    def odd_even(self):
        print('Juft' if self.a % 2 == 0 else 'Toq')

oson4 = Oson4(10)
oson4.odd_even()


# -------------------------------- 5 --------------------------------
# "Oson5" nomli klass elon qililar. Bu klassda "a" va "b" integer o'zgaruvchisi bor.
# daraja() - bu funksiya klassdagi "a" ni "b" chi darajasini print qilsin.

class Oson5:
    def __init__(self, a, b):
        self.a = a 
        self.b = b

    def daraja(self):
        print(f"a^b={self.a ** self.b}")

oson5 = Oson5(2, 5)
oson5.daraja()


# -------------------------------- 6 --------------------------------
# "MyClass6" nomli klass elon qililar. Bu klassda "words" list bo'sh o'zgaruvchisi bor.
# add_word(word) - bu funksiya "words" ga element qo'shib qo'ysin.
# remove(word) = bu funksiya "words" da "word" ni o'chirib tashlasin.

class MyClass6:
    def __init__(self, words=[]):
        self.words = words
    
    def add_word(self, word):
        if word not in self.words:
            self.words.append(word)
        else:
            print(f"'{word}' allaqachon words list mavjud!")

    def remove_word(self, word):
        if word in self.words:
            self.words.remove(word)
        else:
            print(f"'{word}' words list da mavjud emas!")

myclass6 = MyClass6()

myclass6.add_word('apple')
myclass6.add_word('banana')
myclass6.add_word('cherry')
myclass6.add_word('cherry')

myclass6.remove_word('cherry')



# -------------------------------- 7 --------------------------------
# "MyClass7" nomli klass elon qiling. Bu klassda bo'sh "myDict" dictionary o'zgaruvchisi bor.
# add_elem(key, val) - bu funksiya "myDict" "key" ni qiymatiga teng bo'lgan key bo'lmasa "val" ni add qilsin, bor bolsa xech narsa qilmasin.
# update_elem(key, val) - bu funksiya "myDict" shu "key" ni qiymatiga teng bolgan key bo'lsa "val" ni update qilsin, yoq bolsa xech narsa qilmasin.

class MyClass7:
    def __init__(self, myDict = {}):
        self.myDict = myDict

    def add_elem(self, key, val):
        if key not in self.myDict:
            self.myDict[key] = val

    def update_elem(self, key, val):
        if key in self.myDict:
            self.myDict[key] = val

myClass7 = MyClass7()

myClass7.add_elem('name', "Jack")
myClass7.add_elem('surname', "Smith")

myClass7.update_elem('name', 'Mark')
myClass7.update_elem('age', 20)

print(myClass7)



# -------------------------------- 8 --------------------------------
# 8. "MyClass8" nomli klass elon qililar. Bu klassdan "numbers" list o'zgaruvchisi bor.
# compare_lists(new_list) - bu funksiya klassdagi "numbers" ni elementlar yig'indisi 
# "new_list" ni elementlar yig'indisidan kattaligni aniqlab katta listni print qilsin.

from functools import reduce

class MyClass8:
    def __init__(self, numbers):
        self.numbers = numbers

    def compare_lists(self, new_list):
        if reduce(lambda a, b: a + b, self.numbers) > reduce(lambda a, b: a + b, new_list):
            print('numbers', self.numbers)
        else:
            print('new_list', new_list)

myclass8 = MyClass8([1,2,3,4])

myclass8.compare_lists([2,3,4,5])



# -------------------------------- 9 --------------------------------
# "MyClass9" nomli klass elon qililar. Bu klassdan "list1" va "list2" list o'zgaruvchilari bor.
# list1_max() - bu funksiya klassdagi "list1" dan maximumni topib return qilsin.
# list2_max() - bu funksiya klassdagi "list2" dan maximumni topib return qilsin.
# sum_of_two_max() - bu funksiya klassdagi list1_max() va list2_max() foydalanib ikkita maximumni topib yig'indisini print qilsin.

class MyClass9:
    def __init__(self, list1, list2):
        self.list1 = list1
        self.list2 = list2

    def list1_max(self):
        return max(self.list1)

    def list2_max(self):
        return max(self.list2)
    
    def sum_of_two_max(self):
        print(f"Yig'indi: {self.list1_max() + self.list2_max()}")

myclass9 = MyClass9([1,2,3,4], [2,3,4,5])

print(myclass9.list1_max())
print(myclass9.list2_max())
myclass9.sum_of_two_max()



# -------------------------------- 10 --------------------------------
# "MyClass10" nomli klass elon qililar. Bu klass "numbers" list o'zgaruvchilari bor.
# divide(d) - bu funksiya klassadagi "numbers" list elementlarini "d" qoldiqsiz bo'linsa bitta listga yig'sin funksiyani ichida.
# va funksiya oxirida bolinadigonlarni listini return qilsin.

class MyClass10:
    def __init__(self, numbers):
        self.numbers = numbers

    def divide(self, d):
        return [num for num in self.numbers if num % d == 0]

myclass10 = MyClass10([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])

result = myclass10.divide(2)
print(result)