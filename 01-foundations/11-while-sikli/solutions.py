# ======================================== Topshiriqlar ========================================

# 1. While siklidan foydalanib print qiling:
# 1
# 22
# 333
# 4444
# 55555

count = 1

while count <= 5:
    print(f"{count}" * count)
    count += 1



# 2. While dan foydalanib sondagi raqamlar yig'indisini topadigan dastur tuzing.
# input: 555   output: 15
# input: 8125   output: 16

son = input("Son kiriting: ").strip()

sum = 0
index = 0

while index < len(son):
    print(son[index])
    sum += int(son[index])
    index += 1

print(f"input: {son} output: {sum}")


# 3. While orqali 1 dan 100 gacha bo'lgan toq solar yig'indisini topuvchi dastur tuzing

sum = 0
count = 1

while count <= 100:
    if count % 2 == 1:
        sum += count
    count += 1

print(f"1-100 ga toq sonlar yig'indisi: {sum}")



# 3. While orrqali Ro'yxatdagi 2-eng katta sonni topuvchi dastur yozing

numbers = [1, 100, 44, 32, 432, 0, -10, 234]

son1 = 0
son2 = 0

index = 0

while index < len(numbers):
    if numbers[index] > son1:
        son1 = numbers[index]

    if numbers[index] > son2 and numbers[index] < son1:
        son2 = numbers[index]

    index += 1

print(f"son1: {son1}, son2: {son2}")



# 4. Taxmin qilish o'yinini simulyatsiya qiladigan dastur yarating. 
# Dastur 1 dan 100 gacha bo'lgan tasodifiy sonni yaratishi va 
# foydalanuvchidan raqamni taxmin qilishni so'rashi kerak. 
# Agar foydalanuvchi taxmini haqiqiy raqamdan yuqori bo'lsa, dastur "Juda baland!" va 
# foydalanuvchidan yana taxmin qilishni so'rang. Xuddi shunday, agar foydalanuvchining 
# taxmini haqiqiy raqamdan past bo'lsa, dastur "Juda past!" va foydalanuvchidan yana taxmin 
# qilishni so'rang. Dastur foydalanuvchidan to'g'ri raqamni topmaguncha taxmin qilishni so'rashi kerak.

import random

target = round(random.random() * 100)

while True:
    guess = input('Guess a number: ').strip()

    if not guess.isdigit():
        print("Son bo'lishi kerak.")
    elif int(guess) < 0 or int(guess) > 100:
        print("Son 1-100 oraliqda bo'lishi keark!")
    else:
        guess = int(guess)

        if guess > target:
            print('Juda baland!')
        elif guess < target:
            print('Juda past!')
        else:
            print(f"{guess} - Siz to'g'ri taxmin qildingiz!")
            break



# 5. Svetafor
# Foydalanuvchidan inputda svetavor qaysi rangda deb so’rang. qizil,
# sariq yoki yashil deb yozmoagunicha, bu xato rang deb qayta so’rayvering. Agar shu
# ranglardan birini tanlasa “rahmat, to’g’ri keladi” degan print chiqazing.

while True:
    color = input('Svetavor qaysi rangda?: ')

    if color in ('qizil', 'sariq', 'yashil'):
        print("Rahmat, to'g'ri keladi.")
        break
    else:
        print('Bu xato rang!')



# 6. Tasodifiy Sonni Topish O'yini: 
# Kompyuter 1 dan 10 gacha bo'lgan tasodifiy son o'ylaydi. 
# Foydalanuvchidan ushbu sonni topishni so'rang. Foydalanuvchi to'g'ri sonni
# topguncha davom etadi. Har bir noto'g'ri urinishdan so'ng, "Noto'g'ri, qayta urinib
# ko'ring" deb chiqaring. To'g'ri topilganda, "Tabriklaymiz, siz topdingiz!" deb chiqaring.
# Ko'rsatma: random. dan foydalanib tasodifiy son yarating va while sikli yordamida foydalanuvchi kiritmalarini tekshiring.

import random

tasodifiy_son = round(random.random() * 10)

while True:
    taxminiy_son = input('Guess a number: ')

    if not taxminiy_son.isdigit():
        print("Son bo'lishi kerak!")
    elif int(taxminiy_son) < 0 or int(taxminiy_son) > 10:
        print("Son 1-10 oraliqda bo'lishi keark!")
    else:
        taxminiy_son = int(taxminiy_son)

        if taxminiy_son > tasodifiy_son:
            print("Noto'g'ri, qayta urinibko'ring")
        elif taxminiy_son < tasodifiy_son:
            print("Noto'g'ri, qayta urinibko'ring")
        else:
            print(f"{taxminiy_son} - Tabriklaymiz, siz topdingiz!")
            break




# 7. Do'stlar Ro'yxatini Yaratish:
# ● Vazifa: Foydalanuvchidan do'stlarining ismlarini kiritishni so'rang.
# Foydalanuvchi "stop" deb yozmaguncha, yangi ismlar qo'shilaveradi. Oxirida
# barcha do'stlarining ismlari ro'yxatini chiqaring.
# ● Ko'rsatma: While sikli va list metodlaridan foydalanib, ro'yxatni shakllantiring.

ism_list = []

while True:
    ism = input("Do'stingizni ismi: ").strip().lower()

    if not ism == 'stop':
        ism_list.append(ism.title())
    else:
        break

print("-- Mening do'stlarim: --")
index = 0
while index < len(ism_list):
    print(f"{index + 1}. {ism_list[index]}")
    index += 1



# 8. Valyuta Ayirboshlash Kalkulyatori: Foydalanuvchiga valyuta ayirboshlash
# imkoniyatini bering. U so'mni dollarga almashtirishi mumkin. Valyuta kurslarini
# oldindan belgilang (masalan, 1 USD = 12,600 so'm). Foydalanuvchi summani
# kiritadi, dastur esa hisob-kitobni chiqaradi. Foydalanuvchi "exit" deb yozmaguncha
# dastur davom etadi.exit deb yozsa dastur to’xtaydi.

dollor = 12600

while True:
    summa = input("Summa: ").strip()

    if summa.lower() == 'exit':
        break
    else:
        result = int(summa) / dollor
        print(f"{summa} so'm = ${result:.2f} teng!")