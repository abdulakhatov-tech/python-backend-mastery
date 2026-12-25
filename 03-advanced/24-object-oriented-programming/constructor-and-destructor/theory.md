# Constructor and Desctuctor

**Konstruktor** - __init__ dunder metodi bo’lib, obyekt yaratishda va initalizatsiya qilishda ishlatiladi.

Konstruktorning asosan  instance variable larni yaratish maqsadida ishlatiladi.

**Pythonda obyekt yaratish 2 bosqichdan iborat:**

1) Ichki tarafdan __new__ metodi obyekt yaratadi 

2) Va __init__() metodidan foydalanib konstruktorni qo’llaymiz va obyektni initalizatsiya qilamiz.

![Constructor](images/image.png)

![Constructor ouput](images/image-1.png)

![Object Creation in Python](images/image-2.png)

Agar bir class dan 4 ta obyekt olsak, konstruktor 4 marta chaqiriladi. Class da doim konstruktor bo’ladi, agar biz __init__() orqali uni yozmasak u odatiy holatida ishlayveradi. 

![Types of constructors](images/image-3.png)

### Default constructor:

![Default constructor](images/image-4.png)

![Default constructor output](images/image-5.png)


### Non-Parametrized Constructor:

![Non-Parametrized constructor](images/image-6.png)

### Parametrized Constructor:

![Parametrized constructor](images/image-7.png)

**Metod 2 turga bo’linadi: Class method (cls) va instance metod (self)**

**Constructor With Default Values**

![Constructor With Default Values](images/image-8.png)

![Constructor with default values output](image-9.png)


### **Constructor Chaining - Zanjirsimon konstruktorlar**

Bola class ning konstruktori ota classning konstruktorini super() metodi orqali chaqira oladi.

![Constructor chaining](images/image-10.png)

![Constructor chaining output](images/image-11.png)


### Konstruktor yordamida class ning obyektlarini sanash:

```python
class Employee:
    count = 0
    def __init__(self):
        Employee.count = Employee.count + 1


# creating objects
e1 = Employee()
e2 = Employee()
e3 = Employee()
print("The number of Employee:", Employee.count)


# Output

## The number of employee: 3
```

---

# Destructor __del__()

OOP da destructor obyekt o’chirilganda chaqiriladi. 

Obyektning reference count (murojaatlar soni) 0 ga teng bo’lsa destruktor chaqiriladi. 

del object_name - orqali obyektni destruktorini ishga tushiramiz va u garbage collector ga tushadi.

![Destructor](images/image-12.png)


```python
class Student:

    # constructor
    def __init__(self, name):
        print('Inside Constructor')
        self.name = name
        print('Object initialized')

    def show(self):
        print('Hello, my name is', self.name)

    # destructor
    def __del__(self):
        print('Inside destructor')
        print('Object destroyed')

# create object
s1 = Student('Emma')
s1.show()

# delete object
del s1


# Output

# Inside Constructor
# Object initialized

# Hello, my name is Emma

# Inside destructor
# Object destroyed
```

![Working of a destructor in python](images/image-13.png)