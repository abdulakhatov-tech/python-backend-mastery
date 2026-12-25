from services import AuthService, RoomService, GuestService
from utils import print_separator, Rang, MENU_TEXT

class HotelApp:
    def __init__(self):
        self.auth_service = AuthService()
        self.room_service = RoomService()
        self.guest_service = GuestService()

    def require_auth(self):
        if not self.auth_service.is_authenticated:
            print(Rang.BOLD + Rang.QIZIL + "\n❌ Avval login qiling!" + Rang.RESET)
            return self.auth_service.login()
        return True
    
    def run(self):
        while True:
            print_separator(" 🏨 Mehmonxonamizga xush kelibsiz! ")
            print(MENU_TEXT)

            try:
                choice = input("Tanglang (1/2/3/4/0): ").strip()

                if choice == "0":
                    print(Rang.BOLD + Rang.QIZIL + "\nDasturdan chiqdingiz. Xayr! 👋" + Rang.RESET)
                    break

                if not self.require_auth():
                    continue

                match choice:
                    case '1':
                        self.guest_service.show_guests()
                    case '2':
                        self.room_service.show_rooms()
                    case '3':
                        self.guest_service.add_guest()
                    case '4':
                        self.guest_service.remove_guest()
                    case _:
                        raise ValueError("Noto'g'ri tanlov, iltimos qayta urinib ko'ring!")
                    
            except ValueError as e:
                print(Rang.BOLD + Rang.QIZIL + f"\n❌ {e}" + Rang.RESET)