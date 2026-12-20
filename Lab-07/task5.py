import threading
import multiprocessing
# Shared global variable
counter = 0
def increment():
    global counter
    for _ in range(100000):
        counter += 1

# Process worker: uses a shared Value protected by its lock
def increment_shared(shared_counter):
    for _ in range(100000):
        with shared_counter.get_lock():
            shared_counter.value += 1

if __name__ == "__main__":
    # 1. MULTITHREADING
    counter = 0
    t1 = threading.Thread(target=increment)
    t2 = threading.Thread(target=increment)
    t1.start(); t2.start()
    t1.join(); t2.join()
    print("Thread counter:", counter)

    # 2. MULTIPROCESSING (plain global -> each process has its own copy)
    counter = 0
    p1 = multiprocessing.Process(target=increment)
    p2 = multiprocessing.Process(target=increment)
    p1.start(); p2.start()
    p1.join(); p2.join()
    print("Process counter (plain global):", counter)

    # 3. MULTIPROCESSING with shared memory (multiprocessing.Value + Lock)
    shared = multiprocessing.Value('i', 0)
    p1 = multiprocessing.Process(target=increment_shared, args=(shared,))
    p2 = multiprocessing.Process(target=increment_shared, args=(shared,))
    p1.start(); p2.start()
    p1.join(); p2.join()
    print("Process counter (shared Value):", shared.value)