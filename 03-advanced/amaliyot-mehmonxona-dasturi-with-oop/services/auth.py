from utils import Rang

class AuthService:
    def __init__(self):
        self.is_authenticated = False

    def auth(self, func):
        def wrapper(*args, **kwargs):
            global is_authenticated

            if not is_authenticated:
                print(Rang.BOLD + Rang.QIZIL + f"\n❌ Avval login qiling!" + Rang.RESET)

                self.login_user()

                if not is_authenticated:
                    return

            return func(*args, **kwargs)
        
        return wrapper

    def login(self):
        while True:
            try: 
                username = input('Username (admin): ').strip()

                if not username:
                    raise ValueError("Username is required")
                elif username != 'admin':
                    raise ValueError("Username is incorrect!")
                else:
                    print(Rang.BOLD + Rang.YASHIL + f"✅ Username is correct!\n" + Rang.RESET)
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
                    print(Rang.BOLD + Rang.YASHIL + f"✅ Password is correct!\n" + Rang.RESET)

                    self.is_authenticated = True
                    break

            except ValueError as e:
                print(Rang.BOLD + Rang.QIZIL + f"\n❌ {e}" + Rang.RESET)

        return True