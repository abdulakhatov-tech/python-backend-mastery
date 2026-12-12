# ======================================== Topshiriqlar ========================================

# 1. Ob-have tavsifi:
# Foydalanuvchidan ob-havo haroratini inputda so'rang.
# Agar harorat 0 dan past bo'lsa, "Sovuq" deb print chiqaring.
# Agar 0 dan 20 gacha bo'lsa, "Salqin".
# Agar 21 dan 30 gacha bo'lsa, "Iliq".
# Agar 31 dan yuqori bo'lsa, "Issiq" deb chiqaring.

harorat = input("Havo harorati: ")

if harorat.isdecimal():
    harorat = int(harorat)
    if harorat < 0:
        print("Sovuq")
    elif harorat >= 0 and harorat <= 20:
        print("Salqin")
    elif harorat >= 21 and harorat <= 30:
        print("Salqin")
    else:
        print("Issiq")
else:
    print("Faqat son kiriting!")


# 2. Internet-do'kon Chegirmasi:
# Foydalanuvchidan xarid summasini so'rang. Agar summa
# 50,000 so'mdan kam bo'lsa, chegirma yo'q. Agar 50,000 dan 100,000 so'mgacha bo'lsa,
# 5% chegirma. Agar 100,000 so'mdan yuqori bo'lsa, 10% chegirma hisoblang va yakuniy
# narxni chiqaring.

xarid_summasi = int(input('Xarid summasi: '))
chegirma = 0

if xarid_summasi < 50000:
    chegirma = 0
    print("Chegirma yo'q")
elif xarid_summasi >= 50000 and xarid_summasi < 100000:
    chegirma = 5
    print("5% chegirma")
else:
    chegirma = 10
    print("10% chegirma")

chegirma_summasi = xarid_summasi * chegirma / 100
yakuniy_narx = xarid_summasi - chegirma

print(f"Chegirma summasi: {chegirma_summasi} so'm")
print(f"Yakuniy narx: {yakuniy_narx} so'm")


# 3. Tizimga kirish:
# Foydalanuvchidan login va parolni so'rang. Agar login "admin" va parol
# "12345" bo'lsa, "Xush kelibsiz, admin!" deb chiqaring. Agar login yoki parol noto'g'ri bo'lsa,
# "Login yoki parol xato" deb chiqaring.

login = 'admin'
parol = '12345'

if login == 'admin' and parol == '12345':
    print("Xush kelibsiz, admin!")
else:
    print('Login yoki parol xato')



# 4. Film Yosh Cheklovi
# Foydalanuvchidan yoshini so'rang. Agar yosh 13 dan kichik bo'lsa,
# "Sizga ushbu film tavsiya etilmaydi" deb chiqaring. Agar 13 dan 17 gacha bo'lsa, "Siz filmni
# ota-onangiz bilan ko'rishingiz mumkin". Agar 18 va undan katta bo'lsa, "Siz filmni tomosha
# qilishingiz mumkin" deb chiqaring.

user_age = int(input("Yoshingiz: "))

if user_age < 13:
    print("Sizga ushbu film tavsiya etilmaydi")
elif user_age >= 13 and user_age <= 17:
    print("Siz filmni ota-onangiz bilan ko'rishingiz mumkin.")
else:
    print("Siz filmni tomosha qilishingiz mumkin.")



# 5. Restoran Menyusi: 
# Foydalanuvchiga menyudan taom tanlash imkoniyatini bering: 1 - "Osh", 2 - "Mastava", 3 - "Shashlik". 
# Tanlovga qarab taomning narxi va tayyorlanish vaqtini chiqaring.

choice = int(input("""Restoran Menyusi:
    1 - Osh
    2 - Mastava
    3 - Shashlik
(1/2/3): """))

if choice == 1:
    print("Osh 10 daqiqada tayyor bo'ladi.")
elif choice == 2:
    print("Mastava 1 soatda tayyor bo'ladi.")
elif choice == 3:
    print("Shashlik tayyor")
else:
    print("Menyumizda bunday taom mavjud emas!")


# 6. Email Tekshiruvi: 
# Foydalanuvchidan email manzilini inputda kiritishni so'rang. Agar emailda "@" belgisi va "." nuqtasi bo'lmasa, 
# "Noto'g'ri email manzili" deb chiqaring. Aks holda, "Email qabul qilindi" deb chiqaring. Yordam: find() string metodidan foydalaning. Masalan if matn.find(“belgi”) == -1 bo’lsa demak belgi matnda topilmagan bo’ladi.

email = input("Email: ")

if email.find('@') == -1 and email.find('.') == -1:
    print("Noto'g'ri email manzili")
else:
    print("Email qabul qilindi.")



# 7. Talaba Baholash Tizimi: 
# Foydalanuvchidan olgan ballini so'rang (0 dan 100 gacha).
# Quyidagi mezonlarga ko'ra bahoni print qiling:
# ● 86 dan 100 gacha: 5 baho
# ● 70 dan 85 gacha: 4 baho
# ● 55 dan 69 gacha: 3 baho
# ● 55 dan past: 2 baho

ball = int(input("Necha ball oldingiz?: "))

if ball < 55:
    print('2 baho')
elif ball >= 55 and ball <= 69:
    print('3 baho')
elif ball >= 70 and ball <= 85:
    print("4 baho")
elif ball >= 86 and ball <= 100:
    print('5 baho')
else:
    print("Bunday ball mavjud emas!") 



# 8. Bankomat Pul Yechish: 
# Foydalanuvchidan kartasidagi summani va yechmoqchi bo'lgan summani so'rang. 
# Ya’ni 2 ta input bo’ladi. Agar kartadagi puli yechiladigan puldan kam bo'lsa, 
# "Hisobda yetarli mablag' mavjud emas" deb print chiqaring. Agar yechiladigan
# summa 5 000 so'mdan kam bo'lsa, "Minimal yechish summasi 5 000 so'm" deb chiqaring.
# Aks holda, "Pul muvaffaqiyatli yechildi" deb print chiqaring va kartadagi qolgan mablag'ni print qiling.

user_balance = int(input('Foydalanuvchi balansini kiriting: '))
user_widthdrawal = int(input("Yechmoqchi bo'lgan summani kiriting: "))

if user_balance < user_widthdrawal:
    print("Hisobda yetarli mablag' mavjud emas!")
elif user_widthdrawal < 5000:
    print("Minimal yechish summasi 5000 so'm")
else:
    print("Pul muvaffaqiyatli yechildi:")
    user_balance -= user_widthdrawal
    print(f"Qolgan mablag': {user_balance} so'm")



# 9. Ish Jadvalini Tekshirish: 
# Foydalanuvchidan haftaning kunini so'rang (Dushanba, Seshanba, ... , Yakshanba). '
# 'Agar kun "Shanba" yoki "Yakshanba" bo'lsa, "Bugun dam olish kuni" deb chiqaring. Aks holda, "Bugun ish kuni" deb chiqaring.

hafta_kuni = input("Hafta kunini kiriting: ").strip().title()

if hafta_kuni in ('Shanba', 'Yakshanba'):
    print("Bugun dam olish kuni")
elif hafta_kuni in ('Dushanba', 'Seshanba', 'Chorshanba', 'Payshanba', 'Juma'):
    print("Bugun ish kuni")
else:
    print("BUNDAY HAFTA KUNI YO'Q!")



# 10. Mobil Tarif Tanlash: 
# Foydalanuvchidan oyiga qancha internet trafikidan foydalanishini so'rang (GB da). 
# Agar trafik 1 GB dan kam bo'lsa, "Sizga 'Mini' tarifi mos keladi" deb chiqaring. 
# Agar 1 GB dan 5 GB gacha bo'lsa, "Sizga 'Standard' tarifi mos keladi". 
# Agar 5 GB dan yuqori bo'lsa, "Sizga 'Unlimited' tarifi mos keladi" deb chiqaring.

trafik = int(input('Oyiga necha GB internet trafik foydalanasiz?: ').strip())

if trafik < 1:
    print("Sizga 'Mini' tarifi mos keladi")
elif trafik >= 1 and trafik < 5:
    print("Sizga 'Standard' tarifi mos keladi")
else:
    print("Sizga 'Unlimited' tarifi mos keladi")