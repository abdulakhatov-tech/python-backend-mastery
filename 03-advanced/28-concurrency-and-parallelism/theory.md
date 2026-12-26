# Concurrency and Parallelism

```python
import time, os
from threading import Thread, current_thread
from multiprocessing import Process, current_process

COUNT = 200_000_000
SLEEP = 10

def io_bound(sec):
    pid = os.getpid()
    print(f"{pid} * {current_process().name} *{current_thread().name} --> Kutish boshlandi...")
    time.sleep(sec)
    print(f"{pid} * {current_process().name} *{current_thread().name} --> Kutish yakunlandi...")

def cpu_bound(n):
    pid = os.getpid()
    print(f"{pid} * {current_process().name} *{current_thread().name} --> Hisoblash boshlandi...")
    while n > 0:
        n -= 1
    print(f"{pid} * {current_process().name} *{current_thread().name} --> Hisoblash yakunlandi...")

if __name__ == '__main__':
    start = time.time()
    # # 1-holat: Single thread - io_bound -> 20.010322332382202 sekund ketdi
    # io_bound(SLEEP)
    # io_bound(SLEEP)

    # 2-holat: multithreading io_bound -> 10.005767107009888 sekund ketdi
    # t1 = Thread(target=io_bound, args=(SLEEP,))
    # t2 = Thread(target=io_bound, args=(SLEEP,))
    # t1.start()
    # t2.start()
    # t1.join()
    # t2.join()

    ###############################################

    # 3-holat: single thread cpu_bound -> 4.546341180801392 sekund ketdi
    # cpu_bound(COUNT)
    # cpu_bound(COUNT)

    # 4-holat: multi thread cpu_bound -> 4.536721706390381 sekund ketdi
    # t1 = Thread(target=cpu_bound, args=(COUNT,))
    # t2 = Thread(target=cpu_bound, args=(COUNT,))
    # t1.start()
    # t2.start()
    # t1.join()
    # t2.join()

    ###############################################
    # 5-holat: multiprocessing cpu_bound -> 2.515916109085083
    # p1 = Process(target=cpu_bound, args=(COUNT, ))
    # p2 = Process(target=cpu_bound, args=(COUNT, ))
    # p1.start()
    # p2.start()
    # p1.join()
    # p2.join()

    # 6-holat: multiprocessing io_bound -> 10.053902864456177
    p1 = Process(target=io_bound, args=(SLEEP, ))
    p2 = Process(target=io_bound, args=(SLEEP, ))
    p1.start()
    p2.start()
    p1.join()
    p2.join()

    # 
    end = time.time()
    print(f"Ketgan vaqt(s): {end - start}")


# Xulosa:
# 1. io_bound: multithreading
# 2. cpu_bound: multiprocessing
```