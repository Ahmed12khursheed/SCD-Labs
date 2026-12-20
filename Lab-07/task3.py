import threading
import time

start = time.time()

def a():
    for i in range(1, 10):
        print(f"A  {time.time()-start:.1f}s")
        time.sleep(0.1)

def b():
    for i in range(1, 4):
        print(f"      B  {time.time()-start:.1f}s")
        time.sleep(0.3)

t1 = threading.Thread(target=a); t2 = threading.Thread(target=b)
t1.start(); t2.start(); t1.join(); t2.join()
