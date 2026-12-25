a = 4

def f1():
    print(a)

f1()

def f2():
    global a
    print(a) # 4
    a+=1

f2()