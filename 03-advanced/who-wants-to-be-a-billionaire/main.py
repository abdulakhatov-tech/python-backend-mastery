import time
import os
import json

from utils import menu_text, answer_labels, tests, users

class Rang:
    RESET = '\033[0m'
    BOLD = '\033[1m'

    QIZIL = '\033[91m'
    YASHIL = '\033[92m'
    SARIQ = '\033[93m'
    MOVIY = '\033[94m'
    MAGENTA = '\033[95m'
    PUSHTI = '\033[95m'
    OQ = '\033[97m'
    KULRANG = '\033[90m'

    BG_QIZIL = '\033[41m'
    BG_YASHIL = '\033[42m'
    BG_MOVIY = '\033[44m'

class FileManager:
    TESTS_FILE = 'database/tests.json'
    USERS_FILE = 'database/users.json'

    @staticmethod
    def load_data(file_name, default_data):
        if not os.path.exists(file_name):
            FileManager.save_data(file_name, default_data)
            return default_data
        
        with open(file_name, 'r', encoding='utf-8') as file:
            return json.load(file)
        
    @staticmethod
    def save_data(file_name, data):
        with open(file_name, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

tests = FileManager.load_data('database/tests.json', tests)
users = FileManager.load_data('database/users.json', users)

class UI:
    @staticmethod
    def colorize(text, color, bold=False):
        prefix = Rang.BOLD if bold else ''
        return f"{prefix}{color}{text}{Rang.RESET}"
    
    @staticmethod
    def print_error(message):
        print(f"\n❌ {UI.colorize(message, Rang.QIZIL)}")

    @staticmethod
    def print_success(message):
        print(f"\n✅ {UI.colorize(message, Rang.YASHIL)}")

    @staticmethod
    def print_separator(text='', length=80, symbol='-', color=Rang.SARIQ, next_line=True):
        line = symbol * length

        print(f"{'\n' if next_line else ''}{line}")
        if text:
            print(Rang.BOLD + color + text + Rang.RESET)
            print(line)

    @staticmethod
    def loading(text='Yuklanmoqda...', duration=1):
        print(text)
        time.sleep(duration)

    @staticmethod
    def print_menu_text():
        print(menu_text)

    @staticmethod
    def clear():
        os.system('cls' if os.name == 'nt' else 'clear')

class Game():
    def __init__(self):
        self.player_name = None
        self.correct_answers = 0
        self.incorrect_answers = 0
        self.answers_after_help = []
        self.help_used = False

    def reset(self):
        self.correct_answers = 0
        self.incorrect_answers = 0
        self.answers_after_help = []
        self.help_used = False

    def get_played_games_count(self):
        for player in users:
            if player['name'] == self.player_name:
                return player['played']
            
        return 0
    
    def get_player_name(self):
        while True:
            try: 
                player_name = input("\nO'yinchini ismi: ").strip().title()

                if not player_name:
                    raise ValueError("Ism bo'sh bo'lishi mumkin emas, iltimos qayta kiriting!")
                elif len(player_name) > 12:
                    raise ValueError("Ism 12 ta belgidan uzun bo'lmasligi kerak, iltimos qayta kiriting!")
                elif player_name.isdigit():
                    raise ValueError("Ism raqamlardan iborat bo'lishi mumkin emas, iltimos qayta kiriting!")
                
                if player_name not in [player.get('name') for player in users]:
                    users.append({
                        "name": player_name,
                        "played": 0,
                        "best_score": 0
                    })
                else:
                    print(
                        UI.colorize(
                            text=f"\nXush kelibsiz, {player_name}! Siz allaqachon o'yinni o'ynagansiz.", 
                            color=Rang.YASHIL
                        )
                    )
                
                return player_name

            except ValueError as error:
                UI.print_error(error)

    def start_game(self):
        self.reset()

        self.player_name = self.get_player_name()

        UI.loading(text=UI.colorize(f"\n{self.player_name}, O'yin boshlanmoqda... Iltimos kuting...", color=Rang.YASHIL), duration=1)

        UI.print_separator(" 🎲 O'yin boshlandi! 🎲 ")
        print(UI.colorize(text=f"O'yinlar soni: {self.get_played_games_count()}", color=Rang.MOVIY))

        for question_idx, question in enumerate(tests):
            if self.incorrect_answers > 0:
                break

            question_number = question_idx + 1

            UI.print_separator(next_line = False if question_idx == 0 else True)

            print(
                UI.colorize(
                    text=f"Savol ({question_number}/{len(tests)})\n", 
                    bold=True, 
                    color=Rang.MOVIY
                )
            )

            print(
                UI.colorize(
                    text=f"{question_number}. {question.get('question', '')}\n", 
                    color=Rang.OQ, 
                    bold=True
                )
            )

            for answer_idx, answer in enumerate(question['answers']):
                print(f"   {answer_labels[answer_idx]}) {answer['key']}")

            print(
                UI.colorize(
                    text="\n   h - yordam (1 marta ishlatish mumkin)" if not self.help_used else "\n   h - yordam (Allaqachon ishlatgansiz)",
                    color=Rang.KULRANG,
                )
            )

            while True:
                user_answer = input(
                    UI.colorize(
                        text="\nJavobni tanlang (a/b/c/d) yoki yordam uchun 'h': ",
                        color=Rang.KULRANG
                    )
                ).strip().lower()

                if user_answer == 'h':
                    if self.help_used:
                        UI.print_error("Siz yordamni allaqachon ishlatgansiz!")
                        continue

                    self.help_used = True

                    wrong_answers = []

                    for answer_idx, answer in enumerate(question['answers']):
                        if not answer['isTrue']:
                            wrong_answers.append(answer_idx)

                    self.answers_after_help = wrong_answers[:2]

                    print("\nQaytadan javoblarni tanlang:\n")

                    for ans_idx, ans in enumerate(question['answers']):
                        if ans_idx in self.answers_after_help:
                            continue

                        print(f"   {answer_labels[ans_idx]}) {ans['key']}")

                    continue
                   

                if user_answer not in answer_labels:
                    UI.print_error("Noto'g'ri javob, iltimos a, b, c, d yoki h kiriting!")
                    continue

                answer_index = answer_labels.index(user_answer)
                if question['answers'][answer_index]['isTrue']:
                    UI.print_success("To'g'ri javob!")
                    self.correct_answers += 1
                    break

                else:
                    UI.print_error("Noto'g'ri javob!")
                    self.incorrect_answers += 1
                    break

        if self.player_name not in [player.get('name') for player in users]: 
            users.append({
                    "name": self.player_name,
                    "played": self.get_played_games_count() + 1,
                    "best_score": max(self.correct_answers, next((player.get('best_score', 0) for player in users if player['name'] == self.player_name), 0))
                })
        else:
            for player in users:
                if player['name'] == self.player_name:
                    player['played'] = self.get_played_games_count() + 1
                    player['best_score'] = max(self.correct_answers, player.get('best_score', 0))
                    break

            FileManager.save_data("database/users.json", users)
        
        UI.print_separator("📊 O'yin Natijasi", color=Rang.MAGENTA)
        print(f"Istirokchi: {UI.colorize(text=self.player_name, color=Rang.YASHIL, bold=True)}")
        print(f"To'g'ri javoblar: {UI.colorize(text=str(self.correct_answers), color=Rang.YASHIL, bold=True)}/{len(tests)}")

        wanna_play_again = input(UI.colorize("\nYana o'ynashni xohlaysizmi? (ha/yo'q): ", color=Rang.KULRANG)).strip().lower()
        if wanna_play_again == 'ha':
            self.start_game()
        else:
            UI.print_success("Juda yaxshi o'yin ko'rsatdingiz! 👋")

    def show_reyting(self):
        UI.print_separator(" 🏆 Reytinglar: ")
        print(UI.colorize(text="№.| Name         | Played   | Best score", color=Rang.MOVIY, bold=True))

        for player_idx, player in enumerate(users, start=1):
            UI.print_separator(next_line=False)

            played = player.get('played', 0)
            best_score = player.get('best_score', 0)
            print(f"{player_idx} | {player.get('name', '-'):<12} | {f"{played} time{"s" if played > 1 else ""}":<8} | {f"{best_score} point{"s" if best_score > 1 else ""}":<10}")

    def run(self):
        UI.loading(text=UI.colorize(text="\nO'yin yuklanmoqda... Iltimos kuting...", color=Rang.YASHIL), duration=2)

        while True:
            UI.clear()

            UI.print_separator(" 🎮 Who Wants to Be a Billionaire? O'yiniga xush kelibsiz! ")
            UI.print_menu_text()

            try:
                choice = input('Tanlang (1/2/0): ').strip()

                if choice == '0':
                    UI.print_error("Dasturdan chiqdingiz. Xayr! 👋")
                    break

                match choice:
                    case '1':
                        UI.clear()
                        self.start_game()
                    case '2':
                        UI.clear()
                        self.show_reyting()
                    case _:
                        raise ValueError("Noto'g'ri tanlov, iltimos qayta urinib ko'ring!")
                    
            except ValueError as error:
                UI.print_error(error)
                continue

            input(UI.colorize("\nDavom etish uchun 'Enter' tugmasini bosing...", color=Rang.KULRANG))
            UI.clear()

if __name__ == '__main__':
    game = Game()
    game.run()