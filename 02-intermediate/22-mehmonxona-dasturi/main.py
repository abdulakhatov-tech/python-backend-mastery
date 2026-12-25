from datetime import datetime
from utils import Rang, guests, rooms, menu_text, print_separator, room_types

is_authenticated = False

def auth(func):
    def wrapper(*args, **kwargs):
        global is_authenticated

        if not is_authenticated:
            print(Rang.BOLD + Rang.QIZIL + f"\n❌ Avval login qiling!" + Rang.RESET)

            login_user()

            if not is_authenticated:
                return

        return func(*args, **kwargs)

    return wrapper

def login_user():
    global is_authenticated

    while True:
        try:
            username = input('Username (admin): ').strip()

            if not username:
                raise ValueError("Username is required!")
            elif username != 'admin':
                raise ValueError("Username is incorrect!")
            else:
                print(Rang.BOLD + Rang.YASHIL + f"\n✅ Username is correct!" + Rang.RESET)
                break

        except ValueError as e:
            print(Rang.BOLD + Rang.QIZIL + f"\n❌ {e}" + Rang.RESET) 

    while True:
        try: 
            password = input('Password (1234): ').strip()

            if not password:
                raise ValueError("Password is required")
            elif password != '1234':
                raise ValueError("Password is incorrect!")
            else:
                print(Rang.BOLD + Rang.YASHIL + f"\n✅ Password is correct!" + Rang.RESET)

                is_authenticated = True
                break

        except ValueError as e:
            print(Rang.BOLD + Rang.QIZIL + f"\n❌ {e}" + Rang.RESET)

@auth
def guest_list():
    print_separator("Mehmonlar ro'yhati:")
    print(f"ID | {"F.I.SH":<20} | Xona | Xona turi | Bron qilingan sana | To'lov")
    print_separator()

    if len(guests) == 0:
        print(f"\n{"Mehmonlar topilmadi":^100}")
        return 

    for guest in guests:
        id = guest.get('id', '-')
        full_name = f"{guest.get('first_name')} {guest.get('last_name')}"
        room_number = guest.get('room_number', '-')
        room_type = rooms.get(room_number, {}).get('room_type', '-')
        booking_date = guest.get('booking_date', '-')
        price = rooms.get(room_number, {}).get('price', 0)
        payment_status = '✅' if guest.get('is_paid', False) else '❌'

        print(f"{id:<2} | {full_name:<20} | {room_number:<4} | {room_type:<9} | {booking_date:<19}| ${price:.2f} {payment_status}")
    
    print_separator()

    print(Rang.SARIQ + f"Jami mehmonlar: {len(guests)} ta" + Rang.RESET)

@auth
def room_list(rooms=rooms):
    print_separator("Xonalar ro'yhati:" )
    print(f"Xona | Xona turi | Narxi   | Holati   | Yotoq | Qo'shimcha xusuiyatlar ")
    print_separator()

    if len(rooms.keys()) == 0:
        print(f"\n{"Xonalar topilmadi":^100}")
        return 

    for room_number, room_info in rooms.items():
        room_type = room_info.get('room_type', '-')
        price = room_info.get('price', 0)
        status = room_info.get('status', '-')
        beds = str(room_info.get('bed_count', 0)) + ' ta'
        additional_info = room_info.get("additional_info", [])

        if status == 'available':
            status_text = "🟢 Bo'sh"
        elif status == 'occupied':
            status_text = "🔴 Band"
        else:
            status_text = '-'

        additional_info_text = ', '.join(additional_info)
        

        print(f"{room_number:>4} | {room_type:<9} | ${price:.2f} | {status_text:<7} | {beds:<5} | {additional_info_text} ")

    print_separator()

    available_rooms = list(filter(lambda room: room['status'] == 'available', rooms.values()))
    occupied_rooms = list(filter(lambda room: room['status'] == 'occupied', rooms.values()))

    print(Rang.SARIQ + f"Jami xonalar: {len(rooms.items())} ta" + Rang.RESET)
    print(f"🟢 Bo'sh xonalar: {len(available_rooms)} ta")
    print(f"🔴 Band qilingan xonalar: {len(occupied_rooms)} ta")

@auth
def add_guest():
    print_separator("Yangi mehmon qo'shish:")

    while True:
        try:
            first_name = input('Ism: ').strip().capitalize()

            if len(first_name) <= 0:
                raise ValueError("❌ Ism majburiy!")
            if len(first_name) > 10:
                raise ValueError("❌ Ism maksimum 10 ta harfdan iborat bo'lishi kerak!")
            elif not first_name.isalpha():
                raise ValueError("❌Ism faqat harflardan iborat bo'lishi kerak!")
            else:
                print(Rang.YASHIL + f"✅ Ism qabul qilindi: {first_name}" + Rang.RESET)
                break
        except ValueError as e:
            print(Rang.QIZIL + str(e) + Rang.RESET)

    while True:
        try:
            last_name = input('Familiya: ').strip().capitalize()

            if len(last_name) <= 0:
                raise ValueError("❌ Familiya majburiy!")
            if len(last_name) > 15:
                raise ValueError("❌ Familiya maksimum 15 ta harfdan iborat bo'lishi kerak!")
            elif not last_name.isalpha():
                raise ValueError("❌Familiya faqat harflardan iborat bo'lishi kerak!")
            else:
                print(Rang.YASHIL + f"✅ Familiya qabul qilindi: {last_name}" + Rang.RESET)
                break
        except ValueError as e:
            print(Rang.QIZIL + str(e) + Rang.RESET)

    typed_rooms = {}
    available_room_numbers = []

    while True:
        try:
            room_type = input('Xona turi (ekanom/standard/lux): ').strip().lower()

            if room_type not in room_types:
                raise ValueError("❌ Noto'g'ri xona turi!")
            else:
                for key, value in rooms.items():
                    if value['room_type'] == room_type:
                        typed_rooms[key] = value

                available_room_numbers = list([key for key, value in typed_rooms.items() if value['status'] == 'available'])

                if not len(available_room_numbers) > 0:
                    print(Rang.QIZIL + f"❌ {room_type.title()} turida bo'sh xonalar yo'q! Boshqa xona turini tanlang!" + Rang.RESET)
                    typed_rooms.clear()
                    available_room_numbers.clear()
                    continue
                else:
                    print(Rang.YASHIL + f"✅ Xona turi tanlandi: {room_type}" + Rang.RESET)
                    break

        except ValueError as e:
            print(Rang.QIZIL + str(e) + Rang.RESET)

    room_list(typed_rooms)

    other_typed_rooms = list([key for key, value in rooms.items() if value['room_type'] != room_type])
    busy_room_numbers = list([key for key, value in typed_rooms.items() if value['status'] == 'occupied'])

    while True:
        try:
            room_number_input = input(f"\nXona raqamini kiriting: ").strip()

            if not room_number_input.isnumeric():
                raise ValueError("❌ Xona raqami son bo'lishi kerak!")
            
            room_number = int(room_number_input)

            if room_number in busy_room_numbers:
                raise ValueError("❌ Bu xona band!")
            
            if room_number in other_typed_rooms:
                raise ValueError(f"❌ {room_number}-xona boshqa turdagi xonaga mansub!")
            
            if room_number not in available_room_numbers:
                raise ValueError("❌ Bunday xona mavjud emas!")
            
            print(Rang.YASHIL + f"✅ Xona tanlandi: {room_number}-xona" + Rang.RESET)
            break
        except ValueError as e:
            print(Rang.QIZIL + str(e) + Rang.RESET)

    booking_date = datetime.today().strftime("%d-%m-%Y")

    new_guest = {
        'id': str(room_number),
        'first_name': first_name,
        'last_name': last_name,
        'is_paid': True,

        'room_number': room_number,
        'booking_date': booking_date
    }

    guests.append(new_guest)
    rooms[room_number].update({'status': 'occupied'})

    print(Rang.YASHIL + f"\n✅ Yangi mehmon muvaffaqiyatli qo'shildi!" + Rang.RESET)
    print(f"🏨 {first_name} {last_name} → {room_number}-xonaga joylashtirildi")

@auth
def remove_guest():
    guest_list()

    print('\n\n' + '-' * 120)
    print(Rang.BOLD + Rang.SARIQ + "Mehmonlar ro'yhatdan chiqarish:" + Rang.RESET)
    print('-' * 120)

    while True:
        try:
            guest_id = input("\nMehmon IDsini kiriting: ").strip()

            guest = next((g for g in guests if g['id'] == guest_id), None)

            if not guest:
                raise ValueError(f"'{guest_id}' ID li mehmon topilmadi")
            else:
                guests.remove(guest)
                rooms[guest['room_number']]['status'] = 'available'
                print(Rang.YASHIL + "Mehmon muvaffaqiyatli o'chirildi ✅" + Rang.RESET)
                break
        except ValueError as e:
            print(Rang.QIZIL + str(e) + Rang.RESET)

def main():
    is_running = True

    while is_running:
        print_separator(" 🏨 Mehmonxonamizga xush kelibsiz! ")

        print(menu_text)

        try:
            choice = input("Tanglang (1/2/3/4/0): ").strip()

            match choice:
                case '1':
                    guest_list()
                case '2':
                    room_list()
                case '3':
                    add_guest()
                case '4':
                    remove_guest()
                case '0':
                    print(Rang.BOLD + Rang.QIZIL + "\nDasturdan chiqdingiz. Xayr! 👋" + Rang.RESET)
                    is_running = False
                case _:
                    raise ValueError("Noto'g'ri tanlov, iltimos qayta urinib ko'ring!")
        except ValueError as e:
            print(Rang.BOLD + Rang.QIZIL + f"\n❌ {e}" + Rang.RESET)

if __name__ == '__main__':
    main()