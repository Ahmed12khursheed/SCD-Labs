import threading
import time
from multiprocessing import Process

def work():
    for _ in range(5_000_000):
        pass

if __name__ == "__main__":
    # 2 threads
    t0 = time.time()
    ts = [threading.Thread(target=work) for _ in range(2)]
    for t in ts: t.start()
    for t in ts: t.join()
    thread_time = time.time() - t0

    # 2 processes
    t0 = time.time()
    ps = [Process(target=work) for _ in range(2)]
    for p in ps: p.start()
    for p in ps: p.join()
    proc_time = time.time() - t0

    print(f"2 threads   : {thread_time:.3f} s")
    print(f"2 processes : {proc_time:.3f} s")