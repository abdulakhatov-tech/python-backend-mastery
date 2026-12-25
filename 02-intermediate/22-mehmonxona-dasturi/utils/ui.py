class Rang:
    RESET = '\033[0m'
    BOLD = '\033[1m'

    QIZIL = '\033[91m'
    YASHIL = '\033[92m'
    SARIQ = '\033[93m'
    MOVIY = '\033[94m'
    PUSHTI = '\033[95m'
    OQ = '\033[97m'
    KULRANG = '\033[90m'

    BG_QIZIL = '\033[41m'
    BG_YASHIL = '\033[42m'
    BG_MOVIY = '\033[44m'


def print_separator(text='', length=120, symbol='-', color=Rang.SARIQ):
    line = symbol * length

    print(f"\n{line}")
    if text:
        print(Rang.BOLD + color + text + Rang.RESET)
        print(line)