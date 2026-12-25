# Vorisdorlik va Polimorfizm

**Inheritance** - Vorisdorlik bo’lib, ota class dan bola class ga metod va atributlarning voris bo’lib o’tishiga aytiladi. Ota class - parent class yoki base class deyiladi. Bola class - child class yoki subclass deyiladi.

![Inheritance](images/image.png)

```python
class Person:
   origin_country = "USA"

   def __init__(self, name, age, gender):
     self.name = name
     self.age = age
     self.gender = gender

   def speak(self, words):
     print(f"{self.name} speaks: {words}")


class Employee(Person):
   def __init__(self, name, age, gender, salary, job_title):
     super().__init__(name, age, gender)
     self.salary = salary
     self.job_title = job_title

   def display_info(self):
     print(f"Employee {self.name} works as a {self.job_title}")
```

## Diamond Problem va Method Resolution Order

**Diamond Problem** - Base classdan Left va Right classlar voris olsa va Left va Right Class lardan Child class voris olsa yuzaga keladigan muammo. 

![Diamond problem](images/image-1.png)

```python
class Base:
   def call(self):
     print("Base Class")
     
class Left(Base):
   def call(self):
     print("Left Class")
   
class Right(Base):
   def call(self):
     print("Right Class")
     
class Child(Left, Right):
   pass
```

Child class dan obyekt olinib, call() method chaqirilsa nima natija chiqadi deb o’ylaysiz?

![Output](images/image-2.png)

**MRO - Method Resolution Order** - Multiple Inheretence da bitta method bir nechta parent class larda topilsa qaysi birini ishlatishni aniqlab beradi. 

**MRO** ga ko’ra method avval joriy classdan qidiriladi, agar topilmasa ota classlarning chap tarafdagisidan boshlab, o’ngga qarab qidiradi. Agar topilmasa barcha obyektlarga ota class bo’lmish object class dan qidiradi.

![MRO](images/image-3.png)

Muayyan class MRO sini quyidagicha ko’rsak bo’ladi: class_nomi.mro() 

```python
print(Child.mro())

# Natija:

# [<class 'main.Child'>, <class 'main.Left'>, <class 'main.Right'>, <class 'main.Base'>, <class 'object'>]
```

# Polimorfizm

**Polimorfizm** - bir metod class type yoki data type ga qarab, turli obyektlarda turlicha ishlashidir.

![Polimorfizm](images/image-4.png)

### Polymorphism in Built-in function len()

![len()](images/image-5.png)

![output](images/image-6.png)

![len()](images/image-7.png)

## Polymorphism ni Inheritence bilan ishlashi 

**Method overriding** - Ota classdagi metodni bola classda qayta o’zgartirib yozish.

![Method overriding](images/image-8.png)

```python
class Vehicle:

    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

    def show(self):
        print('Details:', self.name, self.color, self.price)

    def max_speed(self):
        print('Vehicle max speed is 150')

    def change_gear(self):
        print('Vehicle change 6 gear')


# inherit from vehicle class
class Car(Vehicle):
    def max_speed(self):
        print('Car max speed is 240')

    def change_gear(self):
        print('Car change 7 gear')


# Car Object
car = Car('Car x1', 'Red', 20000)
car.show()
# calls methods from Car class
car.max_speed()
car.change_gear()

# Vehicle Object
vehicle = Vehicle('Truck x1', 'white', 75000)
vehicle.show()
# calls method from a Vehicle class
vehicle.max_speed()
vehicle.change_gear()
```

![output](images/image-9.png)


## Build-in funksiyalarni qayta yozish

```python
class Shopping:
    def __init__(self, basket, buyer):
        self.basket = list(basket)
        self.buyer = buyer

    def __len__(self):
        print('Redefine length')
        count = len(self.basket)
        # count total items in a different way
        # pair of shoes and shir+pant
        return count * 2

shopping = Shopping(['Shoes', 'dress'], 'Jessa')
print(len(shopping))
```


![output](image-10.png)


## OOP Qo’shimcha ma’lumotlar:

Classlarni ham decoratsiya qilsa bo’ladi

![Dekoratsiya qilish](images/image-11.png)

__slots__ orqali class obyektida yaratiladigan atributlarni cheklasak bo’ladi:

![slots](images/image-12.png)


**@property** dekoratori orqali classga atribut yaratuvchi metodlar qo’shsak bo’ladi:

```python
import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def yuza(self):
        return math.pi * self.radius ** 2

    @property
    def perimetr(self):
        return 2 * math.pi * self.radius


aylana = Circle(radius=5)

print(aylana.yuza)  # 78.53981633974483
print(aylana.perimetr) # 31.41592653589793
```