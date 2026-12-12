# ======================================== Topshiriqlar ========================================

# 1 Elektron Pochta Manzillarini tekshirish:
# Email manzillar ro'yxati berilgan:
# pochtalar = ["user1@gmail.com", "user2yahoo.com", "user3@outlook.com"]
# for sikli va string metodlari yordamida har bir email manzilida "@" belgisi
# bor-yo'qligini tekshiring: Agar bo'lmasa, "Noto'g'ri email: email_manzi" deb
# chiqaring.

pochtalar = ["user1@gmail.com", "user2yahoo.com", "user3@outlook.com"]

for email_manzi in pochtalar:
    if email_manzi.find('@') == -1:
        print(f"Noto'g'ri email: {email_manzi}")
    else:
        print(f"To'g'ri email: {email_manzi}")


# 2. Parol Kuchini Tekshirish:
# Foydalanuvchilarning parollar ro'yxati berilgan (masalan,["password123", "Qwerty!", "admin", "StrongPass1!"]).
# for sikli va shart operatorlari yordamida har bir parolni tekshiring:
# - Agar uzunligi 8 dan kam bo'lsa, "Juda qisqa"
# - Agar raqam yoki maxsus belgilar bo'lmasa, "Kuchsiz parol"
# - Aks holda, "Kuchli parol"

parollar = ["password123", "Qwerty!", "admin", "superadmin", "StrongPass1!"]

for parol in parollar:
    if len(parol) < 8:
        print(f"{parol:20} -> Juda qisqa")
    else:
        raqam_bor = False
        maxsus_belgi_bor = False

        for harf in parol:
            if harf.isdigit():
                raqam_bor = True
            elif not harf.isalpha():
                maxsus_belgi_bor = True

        if raqam_bor == False and maxsus_belgi_bor == False:
            print(f"{parol:20} -> Kuchsiz parol")
        else:
            print("Kuchli parol")
    

# 3. Ob-havo Ma'lumotlarini Tahlil Qilish:
# Bir hafta davomida kundalik haroratlar ro'yxati berilgan (masalan, [20, 22, 19, 24, 25, 23, 21]).
# for sikli yordamida o'rtacha haroratni hisoblang va har bir kun uchun agar harorat 22 dan yuqori bo'lsa, 
# "Iliq kun", aks holda "Salqin kun" deb chiqaring.

haroratlar = [20, 22, 19, 24, 25, 23, 21]

for harorat in haroratlar:
    if harorat > 22:
        print(f"{harorat} -> Iliq kun.")
    else:
        print(f"{harorat} -> Salqin kun.")



# 4. Restoran Buyurtmalari:
# ● Mavjud taomlar ro'yxati berilgan (masalan, ["Osh", "Shashlik", "Manti", “Lag’mon” ]).
# ● Foydalanuvchidan buyurtma kiritishni so'rang.
# ● for sikli yordamida foydalanuvchi kiritgan buyurtma mavjud taomlarga mos
# keladimi-yo'qligini tekshiring:
# ○ Agar mos kelsa, "Buyurtmangiz qabul qilindi" deb chiqaring.
# ○ Aks holda, "Kechirasiz, bunday taom yo'q" deb chiqaring.

mavjud_taomlar = ["Osh", "Shashlik", "Manti", "Lagmon" ]
buyurtma = input("Buyurtma bering: ").lower()
topildi = False

for taom in mavjud_taomlar:
    if taom.lower() == buyurtma:
        topildi = True
        break

if topildi:
    print("Buyurtmangiz qabul qilindi")
else:
    print("Kechirasiz, bunday taom yo'q")




# 5. Anketa Tahlili:
# ● Foydalanuvchilarning yoshlari ro'yxati berilgan (masalan, [16, 21, 17, 30, 25]).
# ● for sikli yordamida har bir foydalanuvchining yoshini tekshiring:
#   ○ Agar yosh 18 dan kichik bo'lsa, "Yosh chegarasiga yetmagan" deb chiqaring.
#   ○ Aks holda, "Xush kelibsiz" deb chiqaring.

age_list = [16, 21, 17, 30, 25]

for age in age_list:
    if age < 18:
        print('Yosh chegarasiga yetmagan')
    else:
        print("Xush kelibsiz!")



# 6. Mobil Ilova Bildirishnomalari: 
# Bildirishnomalar sarlavhalari ro'yxati berilgan
# xabarlar=["Yangi xabar", "Batareya past", "Yangilanish mavjud"]).
# for sikli yordamida agar sarlavha "Batareya past" bo'lsa,"Telefoningizni
# quvvatlang" deb print chiqaring.

xabarlar=["Yangi xabar", "Batareya past", "Yangilanish mavjud"]

for xabar in xabarlar:
    if xabar == 'Batareya past':
        print("Telefoningizni quvvatlang")



# 7. Fayllarni guruhlash:
# fayllar = [ “kitob.jpg”, “ko_ jiguli.mp3”, “tabiat.jpg”, “malohat.mp3”, “iphone16.jpg”]
# musiqalar=[ ] va rasmlar=[ ] nomli listlar yarating. Fayllar ustida sikl aylantirib “.jpg”
# larni rasmlar listiga, “.mp3” larni musiqalar listiga qo’shing. Yordam: find() string
# metodi va append() list metodidan foydalaning.

fayllar = [ "kitob.jpg", "ko_ jiguli.mp3", "tabiat.jpg", "malohat.mp3", "iphone16.jpg"]
musiqalar = []
rasmlar = []

for fayl in fayllar:
    if fayl.endswith('.jpg'):
        rasmlar.append(fayl)
    elif fayl.endswith('.mp3'):
        musiqalar.append(fayl)
    else:
        print(f"'{fayl}' - turidagi ma'lumotlar to'plami yo'q")

print('Musiqalar:', musiqalar)
print('Rasmlar:', rasmlar)