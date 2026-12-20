from multiprocessing import Process

def numbers():
    for n in range(1, 11):
        print("Number:", n)

def letters():
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        print("Letter:", c)

if __name__ == "__main__":
    p1 = Process(target=numbers)
    p2 = Process(target=letters)
    p1.start(); p2.start()
    p1.join(); p2.join()
    print("Both processes finished")