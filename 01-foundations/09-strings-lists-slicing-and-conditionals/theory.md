# String va List Slicing & if elif else, in, not in

##  String va List Slicing

[start_index, end_index, step]

```python
matn = 'salom dunyo'

print(matn[0:2]) # sa
print(matn[:2]) # sa

print(matn[1:-1]) # alom duny
print(matn[:11]) # salom dunyo

print(matn[1:11:2]) # ao uy

print(matn[::-1]) # oynud molas
print(matn[::-2]) # ondmls (teskariga ikkitalab)
```

## Shart operatorlari - Conditions: **if elif else**

```python
print("Saylovga xush kelibsiz!")

user = input("Ismingiz: ")
age = int(input("Yoshingiz: "))

if age < 18:
    print("Yoshingiz yetmaydi, ruxsat yo'q!")
else:
    print("Xush kelibsiz!")
```

## **in, not in**

```python
arr = [1, 2, 3, 4, 5]

print(4 in arr) # True
print(4 not in arr) # False
```

### Example - 1
```python
yosh = int(input("Yoshingiz: "))

if yosh < 18:
    print("Voyaga yetmagan")
elif yosh >= 18 and yosh < 30:
    print("Yoshlar toifasi")
elif yosh >= 30 and yosh < 60:
    print("O'rta yosh")
else:
    print("Qariya")
```

### Example - 2
```python
login = 'admin'
parol = '1234'
parol2 = '4321'
parol3 = '1111'

user_login = input("login: ")
user_parol = input("parol: ")


if user_login == login and (user_parol == parol or user_parol == parol2 or user_parol == parol3):
    print("Xush kelibsiz!")
else:
    print("Parol yoki login xato!")
```

### Example - 3
```python
a = int(input("A: "))
b = int(input("B: "))

if a > 3 and b <= 6:
    print(True)
else:
    print(False)
```

### Example - 4
```python
son = input("son: ")

if int(son[0]) == int(son[1]) and int(son[1]) == int(son[2]):
    print('Uchala raqam teng')
else:
    print('rost')
```

### Example - 5
```python
son = int(input("son: "))

if son == 1:
    print("Dushanba")
elif son == 2:
    print("Seshanba")
elif son == 3:
    print("Chorshanba")
elif son == 4:
    print("Payshanba")
elif son == 5:
    print("Juma")
elif son == 6:
    print("Shanba")
elif son == 7:
    print("Yakshanba")
else:
    print("Bunday hafta kuni mavjud emas!")
```