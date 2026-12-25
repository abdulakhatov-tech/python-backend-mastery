from utils import rooms, print_separator

class RoomService:
    def show_rooms(self, selected_rooms=None):
        selected_rooms = selected_rooms or rooms

        print_separator("Xonalar ro'yhati:" )
        print(f"Xona | Xona turi | Narxi   | Holati   | Yotoq | Qo'shimcha xusuiyatlar ")
        print_separator()

        if len(selected_rooms.keys()) == 0:
            print(f"\n{"Xonalar topilmadi":^100}")
            return 

        for room_number, room_info in selected_rooms.items():
            room_type = room_info.get('room_type', '-')
            price = room_info.get('price', 0)
            status = room_info.get('status', '-')
            beds = str(room_info.get('beds', 0)) + ' ta'
            additional_info = room_info.get("additional_info", [])

            if status == 'available':
                status_text = "🟢 Bo'sh"
            elif status == 'occupied':
                status_text = "🔴 Band"
            else:
                status_text = '-'

            additional_info_text = ', '.join(additional_info)
            

            print(f"{room_number:>4} | {room_type:<9} | ${price:.2f} | {status_text:<7} | {beds:<5} | {additional_info_text} ")