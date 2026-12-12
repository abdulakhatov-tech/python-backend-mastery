g = [1,2,3,4,5,6,7,8,9]

def draw():
    print(f"""
        {g[0]} | {g[1]} | {g[2]}
        ---------
        {g[3]} | {g[4]} | {g[5]}
        ---------
        {g[6]} | {g[7]} | {g[8]}
    """)
draw()

def fn(option):
    while True:
        x = input(f'{option}=')

        if x.isdigit():
            x = int(x)
            if x < 10:
                if g[x-1] == 'x' or g[x-1] == '0':
                    print(f"Bu katak allaqachon '{g[x-1]}' egallangan")
                else:
                    g[x-1] = option
                    draw()
                    break
            else:
                print(f"{option} 1-9 oralig'idagi son bo'lishi kerak!")
        else:
            print(f"{option} 1-9 oralig'idagi son bo'lishi kerak!")
    
    if (g[0] == g[1] and g[1] == g[2]) or (g[3] == g[4] and g[4] == g[5]) or (g[6] == g[7] and g[7] == g[8]) or (g[0] == g[3] and g[3] == g[6]) or (g[1] == g[4] and g[4] == g[7]) or (g[2] == g[5] and g[5] == g[8]) or (g[0] == g[4] and g[4] == g[8]) or (g[2] == g[4] and g[4] == g[6]):
        print(f"{option} yutdi! Tamom")
        return True

while True:    
    if fn('x'):
        break
    elif fn('0'):
        break