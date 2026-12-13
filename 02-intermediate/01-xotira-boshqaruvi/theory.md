# Xotira boshqaruvi

There is a **struct** called a **PyObject**, the **grand-daddy of all objects in Python**, contains only two things:
- **ob_refcnt**: reference count - murojatlar soni
- **ob_type**: pointer to another type

**Garbage Collector = agar ref_cnt 0 ga teng bo'lsa, o'sha obyektni o'chiradi.!**

```python
a = 1
b = 1
c = 1

name1 = 'salom'
name2 = 'salom'
```

![Object reference count](images/object-reference-count.png)

---

### Pythonda xotiraning bo'laklari bor. Aperativ xotira (RAM)

- **Arena** - eng katta bo'lagi. U 256 kilobayt.
- **Pool** - 4 kilobayt.
- **Block** - eng kichik bo'lak.

![Arena](images/arena.png)

- Agar bizning o'zgaruvchilarimizning kattaligi **1-8 bytes** gacha bo'lsa, u **8** lik blockga tushadi.
- Agar kattaligi **9-16 bytes** bo'lsa, u **16** lik blockga tushad. Va hkz...

![Block sizes](images/block-sizes.png)

---

### Pool'ning 3 xil turi mavjud:

- **used** - ishlatilgan
- **full** - to'la
- **empty** - bo'sh

![Pool](images/pool.png)

- **untouched** - ishlatimagan, heli tegilmagan qism.
- **free** - bo'shatilgan. Birinchi ishlatilgan keyinchalik bo'shatilgan. Misol tariqasida: o'zgaruvchi yaratib, keyinchalik o'chirsak shu holatga misol bo'ladi.
- **allocated** - to'lgan.

---

- **freeblocks** -> linked list
- **pools** -> double-linked list
- **arenas** -> double-linked list

---

Arenalar bir nechta bo'lishi mumkin. Ular bir-biriga bog'langan bo'ladi.

![Arenas](images/arenas.png)

---

# **GIL** - Global Interpreter Lock

**Concurrency** - bu bir nechta **thread**(oqim) larning bitta processorda ishlashi. Umuman olganda, thread'lar processorda juda kichik instructionlarga ajratilib(Assemblyga o'xshash), navbatma-natbat bajariladi. Bu instruksiyalar juda kichkina bo'lgani va processor bir soniyada bunaqa instruksiyalardan milliardlab bajargani uchun bizga xuddi bir vaqtda ishlayotgandek tassurot qoldiradi. Concurrency paytida ba'zi o'zgaruvchilarni ikkita thread bir vaqtda o'zgartirishi, buning orqasidan noto'g'ri natijalar kelib chiqishi mumkin (masalan, a=0 o'zgaruvchiga 2 marta 1 qo'shib, natija 1 chiqishi mumkin). Mana bu **race condition** deyiladi.

Race condition'ni oldini olishning bir usuli sifatida **lock** o'ylab topilgan. Lockning ishlashi quyidagicha: biror thread biror o'zgaruvchining qiymatini o'zgartirmoqchi bo'lgan paytda uni **"quflab"** qo'yadi. Shunda o'zgaruvchini bir vaqtda faqat bitta thread o'zgartira oladi. Bu qiymatni olmoqchi bo'lgan boshqa thread qulf ochilishini kutib, ochilgandan keyin yangi qiymatni olib ishlataveradi.

Lock juda yaxshi yechim, lekin bitta jiddiy muammosi bor. Deylik, bitta thread a o'zgaruvchini "lock" qilgan va b ning qiymatini olmoqchi. Ikkinchi thread b ni "lock" qilgan va a ning qiymatini olmoqchi. Shunda ikkita thread yopiq sikl hosil qilib bir-birini quflab qo'yadi. Bu esa dastur o'sha joyda "tiqilib qolishi"ga olib keladi. Mana bu holat **"dead lock"** deyiladi.

Pythonda xotira boshqaruvi avtomatik bajariladi. Ya'ni qaysidir qiymat ishlatilmasa, python uni avtomatik aniqlab, xotiradan bo'shatadi. Buni amalga oshirish uchun python **reference count** degan narsadan foydalanadi. Sodda qilib aytganda, o'sha qiymatdan necha kishi foydalanayotganini sanab turadi. O'sha raqam 0 ga tushganda (demak hech kim ishlatmayabdi) **garbage collector** o'sha qiymatni xotiradan o'chiradi.

**Race condition** hamma joyda sodir bo'lishi mumkin. Shu jumladan reference countda ham. Lekin bu yerda bo'lsa kerakli ma'lumotlar o'chib ketishi yoki keraksiz ma'lumot xotirada qolib ketishi kabi muammolar kelib chiqadi. Buning oldini olish uchun Python reference count uchun ham lock ishlatadi. Lekin yuqoridagi aytilganidek, dead lock muammosini ham hisobga olish kerak. Shuning uchun Python hamma uchun bitta **GIL (Global Interpreter Lock)** ishlatadi. Bu ham oddiy lock kabi ishlaydi, lekin u interpreterda saqlanadi. Qaysidir thread biror o'zgaruvchini o'zgartirmoqchi bo'lsa interpreter **GIL**'ni o'sha threadga vaqtinchalik berib turadi. Thread esa undan o'zgaruvchini emas, uning qiymatidagi reference countni qulflashda foydalanadi. Ishini tugatib bo'lgach, u GIL'ni yana interpreterga qaytaradi va interpreter GIL'ni boshqa threadga beradi... Butun interpreterda bitta GIL bo'lgani uchun dead lock sodir bo'lmaydi. Sababi, qulf bitta, hech kim bir-birini qulflab qo'ymaydi.

Demak, GIL bizning dasturimizdagi o'zgaruvchilar bilan bo'ladigan race condition'ning olidini olish uchun emas, Python'ning ichki, xotira boshqaruv tizimi to'g'ri ishlashi uchun xizmat qiladi.

**Note**

```python
a = 1
```

Agar 2ta joydagi funksiyalar a o’zgaruvchiga bir vaqtda (paralel) murojat qilmoqchi bo’lsa. Bu holatda muammo yuzaga keladi. Ular bir biri bilan kelisha olmay qoladi. Shuning oldini olish uchun, bittasi ishlatayotgan vaqtda a o’zgaruvchini bloklab qo’yadi. Qolganlari kutib turadi ishlatib bo’lishini. Anyan shu holatni oldini olish uchun **GIL - Global Interpreter Lock** o’ylab topilgan.

Pythonda xotira boshqaruvchi avtomatik, dinamik holatda o’zi boshqaradi. Qanday boshqaradi? **Arena**’larga bo’ladi. **Arena**’larning ichida **Pool**’lar bo’ladi. **Pool**’ning ichida **Block**’lar bo’ladi. **Pool**’larning ham 3 xil turi mavjud: **used**, **full**, **empty**. **Block**’larning ham turlari mavjud: **untouched**, **free**, **allocated**.

Yozgan kolarimiz **doimiy xotira**dan joy oladi. O’zgaruvchilarimiz **aperativ xotira(tezkor xotira | RAM)** dan joy oladi. 

![Quiz Test](images/test.png)