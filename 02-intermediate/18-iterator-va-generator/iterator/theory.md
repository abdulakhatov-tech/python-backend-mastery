# Iterator

### **Sequence** vs **Iterable** ning farqi

- **Sequence** - elementlarning **qat'iy tartiblangan to'plami (list, dict, string, tuple). M: list yaratilgandan keyin uning elmenetlarini indexi aslo o'zgarmaydi.

- **Iterable** - elementlarning sikl aylantirishga imkoni bor bo'lgan to'plami.

Barcha **sequence** lar **iterable lekin, barcha **iterable** lar **sequence** emas.

Masalan, set. undan sikl aylantirsa bo'ladi, lekin elementlarni tartiblanmangan.

```python
s = {4, 1, 6}
print(s) # -> {1,4,6}
```

## Iterator nima?

**Iteratorlar** - iterable ustidagi iteratsiyani boshqaradigan obyektlar. Iterator iterable dagi joriy elementni va keyingi elementni doim bilib turadi.

Iterable dan iterator yaratish uchun uni **iter()** funksiyasiga solamiz:

```python
my_list = [1, 2, 3, 4, 5]
my_list_iterator = iter(my_list)

print(type(my_list)) # <class 'list'>
print(type(my_list_iterator)) # <class 'list_iterator'>
```

Iterator iteratsiya qilish uchun **next()** metodidan foydalanadi. Elementlar oxiriga yetganida esa **StopIteration Exception** qaytaradi.

```python
my_list = [1, 2, 3, 4, 5]
my_list_iterator = iter(my_list)

print(next(my_list_iterator)) # 1
print(next(my_list_iterator)) # 2
print(next(my_list_iterator)) # 3
print(next(my_list_iterator)) # 4
print(next(my_list_iterator)) # 5
print(next(my_list_iterator)) # StopIteration
```

## for sikl - Sahna ortiga nazar

for siklidan foydalanganimizda u iterable ustida iteratsiya qiladi. Ya'ni iterable ni iteratorga o'giradi va **next()** metodi orqali keyingi qiymatga o'tadi.

```python
my_list = [1, 2, 3, 4, 5]
my_list_iterator = iter(my_list)

while True:
    try:
        print(next(my_list_iterator))
    except StopIteration:
        break

# Output:
# 1
# 2
# 3
# 4
# 5
```

## Fayl obyekti iteratormi?

Ha, fayl obyekti o'zining iteratori! Biz **iter()** dan foydalanishimiz shart emas. To'g'ridan to'g'ri **next()** ni ishlata olamiz.

```python
f = open(file="world_cyclones.cvs")

f = open(file="2-dars.py")

print(next(f)) # for 1-line
print(next(f)) # for 2-line
print(next(f)) # for 3-line
print(next(f)) # for 4-line
print(next(f)) # for 5-line
print(next(f)) # for 6-line
print(next(f)) # for 7-line

# Output:
# -------------- Google dasturlari --------------

# - Google Account
# - Chrome, extensions
# - Google Meets
# - Gemini
# - Docs and Share
```

## Iteratorni OOP da qurish:

```python
class Counter:
    def __init__(self, low, high):
        self.current = low - 1
        self.high = high

    def __iter__(self):
        return self
    
    def __next__(self):
        self.current += 1
        if self.current < self.high:
            return self.current
        raise StopIteration

for elem in Counter(1, 6):
    print(elem)

# Output:
# 1
# 2
# 3
# 4
# 5
```