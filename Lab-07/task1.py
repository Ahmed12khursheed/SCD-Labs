import threading
import time

def say(msg):
    for _ in range(5):
        print(msg)
        time.sleep(0.1)   # small pause so the interleaving is visible

a = threading.Thread(target=say, args=("Hello from A",))
b = threading.Thread(target=say, args=("Hello from B",))
a.start(); b.start()
a.join(); b.join()
