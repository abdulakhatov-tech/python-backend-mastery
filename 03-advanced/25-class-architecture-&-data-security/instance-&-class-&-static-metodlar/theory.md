# Instance | Class | Static metodlar

- **Instance method**: obyektning o’zgaruvchilaridan(instance variable) foydalanish uchun ishlatiladigan method. Unda **self** parametri bo’lishi shart**. self - obyektni anglatadi.**
- **Class method**: Class ning o’zgaruvchilaridan foydalanish uchun ishlatiladigan method.  Unda **`cls`** parametri bo’lishi kerak. **cls** - o’sha classning o’zini anglatadi.
- **Static method:** Qo’shimcha funksionallar uchun funksiya bo’lib, unda biz obyektning yoki class ning o’zgaruvchilaridan foydalanmaymiz.  `self` va`cls kabi parametrlari bo'lmaydi.`

Class  ichida yaratilgan har qanday metod odatiy holda **instance method** bo’ladi. Biz uni classmethod qilish uchun. **@classmethod** decoratorini ishlatamiz.

![@classmethod](image.png)

Classmethod orqali class o’zgaruvchilariga murojaat qilish:

```python
class Student:
    school_name = 'ABC School'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def change_school(cls, school_name):
        # class_name.class_variable
        cls.school_name = school_name

    # instance method
    def show(self):
        print(self.name, self.age, 'School:', Student.school_name)

jessa = Student('Jessa', 20)
jessa.show()

# change school_name
Student.change_school('XYZ School')
jessa.show()
```

Class methodlar **factory method** yaratish uchun ham ishlatiladi. **Factory method** - turli xil vaziyatlar uchun class obyektini turlicha argumentlar bilan yaratib qaytaradigan method.


```python
from datetime import date

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def calculate_age(cls, name, birth_year):
        # calculate age an set it as a age
        # return new object
        return cls(name, date.today().year - birth_year)

    def show(self):
        print(self.name + "'s age is: " + str(self.age))

jessa = Student('Jessa', 20)
jessa.show()

# create new object using the factory method
joy = Student.calculate_age("Joy", 1995)
joy.show()
```

Statik metodlar class ga tegishli bo’lib, u class yoki obyekt o’zgaruvchilarini ishlatmaydi.

```python
class Employee:
    @staticmethod
    def sample(x):
        print('Inside static method', x)

# call static method
Employee.sample(10)

# can be called using object
emp = Employee()
emp.sample(10)
```

Sometimes, you’ll write code that belongs to a class, but that doesn’t use the object itself at all.


```python
class Employee(object):

    def __init__(self, name, salary, project_name):
        self.name = name
        self.salary = salary
        self.project_name = project_name

    @staticmethod
    def gather_requirement(project_name):
        if project_name == 'ABC Project':
            requirement = ['task_1', 'task_2', 'task_3']
        else:
            requirement = ['task_1']
        return requirement

    # instance method
    def work(self):
        # call static method from instance method
        requirement = self.gather_requirement(self.project_name)
        for task in requirement:
            print('Completed', task)

emp = Employee('Kelly', 12000, 'ABC Project')
emp.work()
```


Static method ni boshqa methoddan chaqirish mumkin:

```python
class Test :
    @staticmethod
    def static_method_1():
        print('static method 1')

    @staticmethod
    def static_method_2() :
        Test.static_method_1()

    @classmethod
    def class_method_1(cls) :
        cls.static_method_2()

# call class method
Test.class_method_1()
```