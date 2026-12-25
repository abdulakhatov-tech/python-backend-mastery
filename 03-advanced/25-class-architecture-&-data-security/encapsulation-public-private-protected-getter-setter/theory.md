# Encapsulation - bu ma’lumotlar va metodlarni bitta birlikda saqlash imkoniyati. 

Ya’ni class yaratganimizda biz inkapsulatsiyadan foydalangan bo’lamiz. Chunki bir class da biz ham attribut, ham metodlardan foydalanamiz

![Encapsulation](images/image.png)

Encapsulation dan foydalanib obyektning ichki ko’rinishini, ma’lumotlarini yashira olamiz:

```python
class Employee:
    # constructor
    def __init__(self, name, salary, project):
        # data members
        self.name = name
        self.salary = salary
        self.project = project

    # method
    # to display employee's details
    def show(self):
        # accessing public data member
        print("Name: ", self.name, 'Salary:', self.salary)

    # method
    def work(self):
        print(self.name, 'is working on', self.project)

# creating object of a class
emp = Employee('Jessa', 8000, 'NLP')

# calling public method of the class
emp.show()
emp.work()
```

![output](images/image-1.png)

### Data/information hiding - Obyektdagi data member(attribut) larni yashirish. Bunga **Access Modifierlar orqali erishamiz.**

![data/information hiding](images/image-2.png)

- **Public Member**: Classdan tashqarida ishlatsa bo’ladigan
- **Private Member**: Faqat class ichida ishlatsa bo’ladigan
- **Protected Member**: Classda va unda voris olgna sub-class larda ishlatsa bo’ladigan

![example](images/image-3.png)


---

## Public Member

```python
class Employee:
    # constructor
    def __init__(self, name, salary):
        # public data members
        self.name = name
        self.salary = salary

    # public instance methods
    def show(self):
        # accessing public data member
        print("Name: ", self.name, 'Salary:', self.salary)

# creating object of a class
emp = Employee('Jessa', 10000)

# accessing public data members
print("Name: ", emp.name, 'Salary:', emp.salary)

# calling public method of the class
emp.show()

# Output

# Name:  Jessa Salary: 10000
# Name:  Jessa Salary: 10000
```

---

## Private Member

Variable ni faqat class ichida ishlatilishi uchun uni e’lon qilayotganda nomi oldidan **double underscore** qo’yamiz: **__salary**

```python
class Employee:
    # constructor
    def __init__(self, name, salary):
        # public data member
        self.name = name
        # private member
        self.__salary = salary

# creating object of a class
emp = Employee('Jessa', 10000)

# accessing private data members
print('Salary:', emp.__salary)

# Output

# Traceback (most recent call last):
#   File "script.py", line 13, in <module>
#     print('Salary:', emp.__salary)
# AttributeError: 'Employee' object has no attribute '__salary'
```

---

## Public Member

```python
class Employee:
    # constructor
    def __init__(self, name, salary):
        # public data members
        self.name = name
        self.salary = salary

    # public instance methods
    def show(self):
        # accessing public data member
        print("Name: ", self.name, 'Salary:', self.salary)

# creating object of a class
emp = Employee('Jessa', 10000)

# accessing public data members
print("Name: ", emp.name, 'Salary:', emp.salary)

# calling public method of the class
emp.show()

# Output

# Name:  Jessa Salary: 10000
# Name:  Jessa Salary: 10000
```

Private memberdan tashqarida foydalanishning 2 usuli bor:

1) private memberga murojaat qiladigan maxsus public metod yaratish

2) **name mangling** dan foydalanish 

1. **public metod yaratish:**

    ```python
    class Employee:
        # constructor
        def __init__(self, name, salary):
            # public data member
            self.name = name
            # private member
            self.__salary = salary

        # public instance methods
        def show(self):
            # private members are accessible from a class
            print("Name: ", self.name, 'Salary:', self.__salary)

    # creating object of a class
    emp = Employee('Jessa', 10000)

    # calling public method of the class
    emp.show()

    # Output
    # Name:  Jessa 
    # Salary: 10000
    ```

2. **Name mangling** - bu usul orqali quyidagi sintaksisdan foydalanib public va protected memberlarga to’g’ridan to’g’ri murojaat qila olamiz: 

    ### ObyektNomi._ClassNomi.__PrivateMemberNomi

    ```python
    class Employee:
        # constructor
        def __init__(self, name, salary):
            # public data member
            self.name = name
            # private member
            self.__salary = salary

    # creating object of a class
    emp = Employee('Jessa', 10000)

    print('Name:', emp.name)
    # direct access to private member using name mangling
    print('Salary:', emp._Employee__salary)

    # Output
    # Name:  Jessa 
    # Salary: 10000
    ```

---

## Protected Member

Variable ni class va undan voris olgan class lar ishlatilishi uchun uni e’lon qilayotganda nomi oldidan underscore qo’yamiz: _salary

```python
# base class
class Company:
    def __init__(self):
        # Protected member
        self._project = "NLP"

# child class
class Employee(Company):
    def __init__(self, name):
        self.name = name
        Company.__init__(self)

    def show(self):
        print("Employee name :", self.name)
        # Accessing protected member in child class
        print("Working on project :", self._project)

c = Employee("Jessa")
c.show()

# Direct access protected data member
print('Project:', c._project)

# Output 
# Employee name : Jessa
# Working on project : NLP
# Project: NLP
```


---

## Getter vs Setter metodlar

Inkapsulatsiyadan samarali foydalanish uchun biz getter va setter metodlardan foydalanishimiz kerak. 

**Getter metodlarni data member ga murojaat qilish uchun, setter metodlarni esa data memberlarni o’zgartirish uchun ishlatamiz.** 

Odatda getter va setterlar 2 ta maqsadda ishlatiladi:

- Private variable larga to’g’ridan-to’g’ri murojaat qilishdan qochish uchun
- Data mamber uchun validatsiya logikasini qo’shish uchun

```python
# private variable larga to’g’ridan-to’g’ri murojaat qilishdan qochish uchun
class Student:
    def __init__(self, name, age):
        
        self.name = name # public member
        self.__age = age # private member

    # getter method
    def get_age(self):
        return self.__age

    # setter method
    def set_age(self, age):
        self.__age = age

stud = Student('Jessa', 14)

# retrieving age using getter
print('Name:', stud.name, stud.get_age())

# changing age using setter
stud.set_age(16)

# retrieving age using getter
print('Name:', stud.name, stud.get_age())

# Output
# Name: Jessa 14
# Name: Jessa 16
```

Validatsiya qo’shish uchun ishlatilishi:

```python
class Student:
    def __init__(self, name, roll_no, age):
        # private member
        self.name = name
        # private members to restrict access
        # avoid direct data modification
        self.__roll_no = roll_no
        self.__age = age

    def show(self):
        print('Student Details:', self.name, self.__roll_no)

    # getter methods
    def get_roll_no(self):
        return self.__roll_no

    # setter method to modify data member
    # condition to allow data modification with rules
    def set_roll_no(self, number):
        if number > 50:
            print('Invalid roll no. Please set correct roll number')
        else:
            self.__roll_no = number

jessa = Student('Jessa', 10, 15)

# before Modify
jessa.show()
# changing roll number using setter
jessa.set_roll_no(120)


jessa.set_roll_no(25)
jessa.show()


# Output
# Student Details: Jessa 10
# Invalid roll no. Please set correct roll number
# Student Details: Jessa 25
```