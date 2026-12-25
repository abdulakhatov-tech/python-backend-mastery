# Generator

Generator - iterator qaytaruvchi funksiya bo'lib, iterator yaratishning oson yo'li hisoblanadi.

- Generator yaratish uchun **return** o'rniga **yield** dan foydalanamiz.

```python
def try_generator(y):
    n = y
    n += 1
    print("Performed addition")
    yield n

    n *= 2
    print("Performed multiplication")
    yield n

result = try_generator(5)

print(next(result))
print(next(result))

# Output:

# Performed addition
# 6
# Performed multiplication
# 12
```

- **yield** ni **return** dan farqi: return funksiyani to'xtatadi, yield esa keyingisiga o'tkazib yuboradi.

![Generator](../images/generator.png)

![Interactive Generator Explorer](../images/interactive-generator-explorer.png)

## Generator va for sikl:

```python
def return_squared(min, max):
    for i in range(min, max):
        yield i**2

result = return_squared(1, 5)

for item in result:
    print(item)

# Output:
# 1 
# 4 
# 9 
# 16
```

## Anonim generator yaratish

Anonim funksiyani lambda orqali yarata olganimiz kabi, anonim generator yaratishning yo'li ham bor. U huddi list comprehension ga o'xshab yaratiladi. Faqat sintaksisda **[]** o'rniga **()** ishlatiladi.

```python
my_list_com = [num for num in range(5)]
print(my_list_com) # [0, 1, 2, 3, 4]

my_generator = (num for num in range(5))

for i in my_generator:
    print(i)

# Output:
# 0
# 1
# 2
# 3
# 4
```

- List comprehension list'ni bittada return qilsa, **generator har bir elementni alohida return qiladi**. Bu - **lazy execution** deb ataladi. Bu generatorga xotiradan tejamkor foydalanish imkonini beradi:

### Generator highly memory efficient than a list comprehension

![Generator vs List](../images/generator-vs-list.png)

![Real World Generator Use Cases](../images/real-world-generator-use-cases.png)