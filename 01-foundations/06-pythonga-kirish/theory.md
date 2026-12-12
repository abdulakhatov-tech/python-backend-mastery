# Pythonga kirish

**Python** - dasturlash tili. U orqali kompyuterga turli vazifalarni bajarish uchun buyruqlar beramiz.

Maslaan:
- Matematik hisob-kitoblar.
- Veb-saytlar yaratish.
- O'yinlar yaratish.
- Ma'lumotlar bilan ishlash.
- Sun'iy intellekt yaratish.

# Python'da ma'lumot turlari (Data Types)

Python'da ma'lumotlar turli xil bo'ladi. Hozircha 4 ta asosiy ma'lumot turini o'rganamiz.

1. **String (str)** - matnli ma'lumot. 
    
    Matnlarni saqlash uchun ishlatiladi.
    
    **Qoida**: Matn qo'shtirnoq (**" "**) yoki birtirnoq (**' '**) ichida yoziladi.

    ```python
    name = "Ali"
    surname = "Valiyev"

    print(name) # Ali
    print(surname) # Valiyev

    print(type(name)) # <class 'str'>
    ```

    Ko'p qatorli matn yozish uchun uchta qo'shtirnoq ishlatiladi:
    
    ```python
    text = """
    Assalomu alaykum!
    Yaxshimisiz?
    """
    ```

2. **Integer (int)** - butun sonlar. 

    Kasr qismi bo'lmagan sonlarni saqlash uchun ishlatiladi. 

    Misollar: **1**, **10**, **-5**, **100**
    ```python
    age = 20

    print(age) # 20

    print(type(age)) # <class 'int'>
    ```

3. **Float (float)** - o'nli (kasr) sonlar

    Kasr qismiga ega sonlarni saqlash uchun ishlatiladi.

    **Misollar**: **10.5**, **3.14**, **-2.5**

    ```python
    price = 10.5

    print(price) # 10.5

    print(type(price)) # <class 'float'>
    ```
    **Eslatma**: Python'da kasr sonlar vergul (,) bilan emas, nuqta (.) bilan yoziladi.

4. **Boolean (bool)** - mantiqiy ma'lumot

    Faqat ikkita qiymat qabul qiladi:
    - **True** - rost, ha.
    - **False** - yolg'on, yo'q.

    ```python
    is_student = True
    is_adult = False

    print(is_student) # True
    print(is_adult) # False

    print(type(is_student)) # <clasas 'bool'>
    ```