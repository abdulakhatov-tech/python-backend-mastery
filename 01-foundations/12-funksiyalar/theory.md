# Funksiyalar

- Yozgan kodlarimizni guruhlash uchun ishlatiladi.
- Qiymat qaytaradigan va qiymat qaytarmasdan shunchaki amal bajaradigan funksiya turlari bor
- Funksiyaning o'zining default qiymati None ga teng

### Example - 1

```python
def print_5_greetings():
    for _ in range(5):
        print("Hello world!")

print_5_greetings()
```


### Example - 2

```python
def sanoq():
    for son in range(1, 40):
        if son % 2 == 0 and son % 3 == 0:
            print(f"{son} -> 2 ga ham 3 ga ham bo'linadi")

sanoq()

```


### Example - 3

```python
def add(a, b): # parameterlar
    return a + b

def subtract(a, b):
    return abs(a - b)

def multiply(a, b): 
    return a * b

def divide(a, b):
    return a / b

add(2, 3) # 2,3 =>  argumentlar
```