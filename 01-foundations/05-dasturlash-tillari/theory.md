# Dasturlash tillari

- Python - **kuchli dinamik** dasturlash tili.
- U ma'lumot turlarini xavfsiz boshqaradi va noto'g'ri amallar haqida darhol xabar beradi.

![alt text](images/image.png)

```python
a = 4
a = "a" # kuchli dinamik
```

- Python - **Interpretatsion dasturlash tili**. Ya'ni u kodlarni qatorma qator o'qiydi va parallelniy ravishda komputer tushunadigan tilga o'girib ketadi. Agar qatorma qator o'qiyotgan vaqtda xatolikga duch kelsa, o'sha qatorni o'zida to'xtaydi. Keyingi qatorlarni o'qiymaydi. Sekinroq ishlaydi, chunki har safar kodlarni machine tiliga o'tkazadi.

- C - **Kompilatsion dasturlash tili**. Ya'ni bittada hamma kodni o'qib chiqadi. Keyin hammasini komputer tushunadigan (machine) tiliga o'tkazadi. Dastur yurg'izilgandan keyin xatoliklar bo'lsa, hammasini birdan ketma-ket ko'rsatadi. Tezroq ishlaydi. Chunki dasturni yurg'izgan vaqtimizda machine tushunadigan tilga o'giradi va eslab qoladi.

- JavaScript - Interpretatsion (ammo hozirgi engine'lar **JIT** kompilatsion ham qiladi). Kod runtime vaqtida bajariladi. Browser yoki Node.js tomonidan o'qiladi.

- Pythonda hamma nars obyekt.

---

- **Set** - Unique values
    ```python
    s = { 1, 2, 3 }
    ```

- **List**
    ```python
    list = [1, 2, 3]
    ```

- **Tuple** - qiymatlarini o'zgartirib bo'lmaydi. Tuple tezroq ishlaydi.
    ```python
    tuple = (1, 2, 3)
    ```

- **Dict** - key-value pairs
    ```python
    student = {
        "ism": "Ali",
        "familiya": "Narmatov",
        "yosh": 20
    }
    ```

---

## Mutable & Immutable

- In python, some objects can change after their creation. They are called **mutable objects**. For example, objects whose type is a list or dictionary are mutable.
    ```python
    list = [1, 2, 3]
    id1 = id(list) # 140001

    list[0] = 999
    # list is now [999, 2, 3]

    id2 = id(list) # 140001

    print(id1 == id2) # True
    
    #The same objects
    ```

- Conversely **immutable objects (o'zgarmas)** can't change after their creation. Examples of immutable types: integer, float, string, typle.
    ```python
    tuple = (1, 2, 3)
    id1 = id(tuple) # 140001

    tuple[0] = 999
    # TypeError! Can't modify

    # To "change":
    tuple = (999, 2, 3)
    id2 = id(tuple) # 140002

    print(id1 == id2) # False

    # Different object!
    ```



![alt text](images/image-1.png)