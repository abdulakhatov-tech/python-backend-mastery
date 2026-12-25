# Closure

## Scope of variable - o'zgaruvchining qamrovi

1. **Global Scope** - o'zgaruvchi funksiyadan tashqarida yaratilganda u o'sha fayldagi barcha funksiyalar uchun acessable bo'ladi.

    ```python
    a = 4 # global

    a = 4

    def f1():
        print(a) # 4

    f1()

    def f2():
        global a # agar o'zgartirmoqchi bo'lsak, global kalit so'zini ishlatishimiz kerak.
        print(a) # 4
        a+=1
        print(a) # 5

    f2()
    ```

2. **Local Scope** - o'zgaruvchi funksiya ichida e'lon qilinganda, u faqat o'sha funksiya uchun acessable bo'ladi.

    ```python
    def f1():
        a = 4 # local
        print(a) # 4
    ```

3. **Nonelocal Scope** - funksiya ichida yaratilgan o'zgaruvchi, funksiya ichidagi boshqa funksiyalar (inner functions) uchun ham acessable bo'ladi.

    ```python
    def f1():
        a = 4

        def f2(): # inner function
            print(a) # nonlocal
    ```

Global o'zgaruvchi funksiya ichida qayta yaratilsa, u o'sha funksiya uchun local bo'ladi.

```python
a = 4
def f1():
    global a
    a = 5
    print(a) # local -> 5

print(a) # global -> 4
```

Ichki funksiya nonlocal o'zgaruvchilarga murojaat qila oladi, lekin o'zgartira olmaydi.

Agar o'zgartirmoqchi bo'lsa **nonlocal** kalit so'zidan foydalanadi.

```python
def f1():
    a = 4
    def f2(): # inner function
        nonlocal a
        a += 2
    f2()
    print(a) # 6

f1()
f2() # -> ishlamaydi
```

Biz f2() ni f1() dan tashqarida charisak u ishlamaydi. Agar ishlagan taqdirda ham u nonlocal bo'lgan a ni topa olmasdan xatolik beradi.

Shu holatda bizga **Closure** yordamga keladi. Closures ichki funksiyani tashqaridan chaqirish imkonini va nonlocal o'zgaruvchilariga murojat qilish imkonini beradi.

### Pythonda funksiyani o'zgaruvchiga tenglay olamiz. Boshqa funksiyaga argument sifatida bera olamiz va funksiya ichida return qilib qaytara olamiz.

```python
def f1():
    a = 4
    return a

x = f1() # 1
f2(f1()) # 2
```

```python
def f(x):
    def g(y):
        return y
    return g

a = 5
b = 1

h = f(a)
natija = h(b)
print(natija) # 1

# yoki
natija = f(a)(b)
print(natija) # 1
```

Agar return g(y) desak bu ishlamaydi.

```python
def f(x):
    def g(y):
        return y
    return g(y)
a = 5
b = 1
h=f(a)  # Xatolik beradi: NameError: name 'y' is not defined
```

Biz osongina 3 qavatli funksiya ham yasay olamiz:

```python
def f(x):
    def g(y):
        def h(z):
            return z
        return h
    return g
a = 5
b = 2
c = 1
f(a)(b)(c)  # Output is 1
```

Biz h=f(a) ni ishlatganimizda f() funksiyadan chiqib ketamiz va g() ga kiramiz. ammo hali ham f ning o’zgaruvchilari **accessable!** Qanday qilib g() hali ham f() ning o’zgaruvchilarini ishlata olyabdi?! 

Chunki endi ichki funkisa g() - **CLOSURE** 

**CLOSURE - tashqi funksiyaning nonlocal o’zgaruvchilarini ishlata olish imkoniyatiga ega ichki funksyadir.**

![Closure](images/closure.png)

“closure” atamasi “close” so’zidan olingan bo’lib, , u free (nonlocal) variable larni ushlab qolgan holda open term ni yopish natijasida vujudga kelgani uchun shunday nomlangan.

```python
def f(x):
    z = 2
    def g(y): # g hali closure emas
        return z*x + y
    return g
a = 5
b = 1
h = f(a) # endi h closure bo'ldi, qaysiki g ga teng bo'lgan.
print(h(b))  # Output is 11
```

![Closure 2](images/closure-2.png)

Python free variable larni saqlab turadi. 

```python
print(h.__code__.co_freevars) # ('x', 'z') 
# ularning qiymatlari esa:
print(h.__closure__[0].cell_contents) # 5
print(h.__closure__[1].cell_contents) # 2
```

Bu closure emas: 

```python
def f(x):
    z = 2
    def g(y):
        return y
    return g
a = 5
b = 1
h = f(a)
print(h(b))  # Output is 1
print(h.__code__.co_freevars) # Output is ()
```

Chunki ichki funksiya z va x dan foydalanmagan! 

```python
def f(x):
    def g(y): #closure
        def h(z): #closure
            return x * y * z
        return h
    return g
a = 5
b = 2
c = 1
f(a)(b)(c)  # Output is 10
```

Bu holatda g() ham, h() ham closure. Nega g() closure? U free variable ishlatmaganku. Ammo uning ichidagi h() ishlatmoqda, va x h() ga g() orqali o’tadi. O’tkazib berish vaqtida g() x ni ishlatgan hisoblanadi. 

Closure sifatida biz lambda funksiya ham ishlata olamiz:

```python
def f(x):
    z = 2
    return lambda y: z*x+y
a = 5
b = 1
f(a)(b)  # Output is 11
```


Masala: Kilometrni metrga metrni esa santimetrga o’girish 

**Composer - 2ta funksiyani qo’shib beruvchi funksiya.**

**Composer yaratamiz:**

```python
def compose(g, f):
    def h(*args, **kwargs): #closure funksiya
        return g(f(*args, **kwargs))
    return h
```

Vazifani bajaramiz:

```python
km_to_m= lambda x: x*1000
m_to_sm= lambda x: x * 100

km_to_sm = compose(m_to_sm, km_to_m)
print(km_to_sm(12))   # Output 1 200 000
```