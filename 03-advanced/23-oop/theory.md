# OOP

### **Paradigma** - muammoni yechish uchun ma'lum tushuncha va texnologiyalar to'plami.

Dasturlash paradigmalari (**Programming Paradigms**) dasturlash tillariga bog'liq emas va asosiy 2ta guruhga bo'linadi: **declerative** vs **imperative**

![Programming Paradigms](images/image.png)

**Object-oriented programming (OOP)** - software design ni **OOAD(object-oriented analysis and design)** dan foydalanib, obyektlarga asoslanib modellash imkonini beradigan dasturlash paradigmasi.

## Class va Obyekt

**Obyektlar** - siz his qilishingiz, boshqarishingiz yoki ta’sir qilishingiz mumkin bo’lgan real-hayot subyektlari. 

Masalan, inson: 

Xususiyatlari (**property): ismi, yoshi, jinsi**    va

Xatti-harakatlari(**behaviors**): yuradi, uxlaydi, yeydi


**Class** - obyekt yaratish uchun shablon yoki qolip deb bilsak bo’ladi. Class ning keyinchalik obyektga o’tadigan maxsus **atributlari** va **metodlari** bo’ladi. 

![Class](images/image-1.png)

**Instance** - Class dan yaratilgan obyekt.  

![Instance](images/image-2.png)

Savol: Sizda bir nechta primitive data type(int, float, bool, string) lar bor. Ularni qanday qilib ma’lum obyektlar uchun birlashtirib ishlatsak bo’ladi? Ya’ni insonning ismi, yoshi, jinsini ifodalamoqchimiz.  

```python
class Person:
    def __init__(self, name, age, gender): #konstruktor
        self.name = name # attribute
        self.age = age # attribute
        self.gender = gender # attribute


Doe = Person(name="Doe", age=20, gender="male") # Instantiate object
Anna = Person(name="Anna", age=18, gender="female") # Instantiate object

print(Doe.name, Doe.age)
print(Anna.name, Anna.age)

# Output:
# Doe 20
# Anna 18
```

**Method** - classga tegishli bo’lgan funksiya

Endi esa unga metod qo’shamiz:

```python
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
    
    def speak(self,word):
        print(f"{self.name} aytadi: {word}")

Doe = Person(name="Doe", age=20, gender="male")
Anna = Person(name="Anna", age=18, gender="female")

Doe.speak("Salom Anna")
Anna.speak("Salom Doe, yaxshimisan?")

# Output:
# Doe aytadi: Salom Anna
# Anna aytadi: Salom Doe, yaxshimisan?
```

## **OOP Prinsplari**

![OOP Prinsplari](images/image-3.png)

### Abstraction

![Abstraction](image-4.png)

Siz avtomobil haydaganda gazni bossangiz yurishni boshlashi va tormozni bosganda to’xtashni boshlashini bilasiz. Va shu bilim asosdia avtomobilni bemalol boshqarasiz. 

![Abstraction 2](images/image-5.png)

Ammo siz har safar tormoz yo gazni boshganda aslida qanday operatsianalar sodir bo’layotganini bilmaysiz.

**Class variable** and **class metod**:

```python
# OOP - Obyektga yo'naltirilgan dasturlash

class Person:
    # class variables
    arms = 2
    legs = 2
    country = "Uzbekistan"

    def __init__(self, name, age, gender):
        # instance variables
        self.name = name
        self.age = age
        self.gender = gender

    # instance method 
    def speak(self, word):
        print(f"{self.name} aytadi: {word}")

    # class method 
    @classmethod
    def change_country(cls, new_country):
        cls.country = new_country

Doe = Person(name="Doe", age=20, gender="male")
Anna = Person(name="Anna", age=18, gender="female")

Doe.speak("Salom Anna")
Anna.speak("Salom Doe, yaxshimisan?")

Person.change_country(Person, 'Russia')

print(Doe.country)
print(Anna.country)
```

**Destructor** - Classdan yaratilgan obyekt hayoti tugaganda avtomatik chaqiriladigan va resurslarni tozalash uchun ishlatiladigan metod

![Quiz test](images/image-6.png)