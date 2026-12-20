import threading
import time

WORDS_FILE = "words.txt"     # separate file containing 100 words (10 lines)
OUTPUT_FILE = "output.txt"   # file created by the Writer thread
lock = threading.Lock()      # keeps printed lines from mixing

def reader():
    name = threading.current_thread().name
    with open(WORDS_FILE, "r") as f:
        for line_no, line in enumerate(f, start=1):
            with lock:
                print(f"[{name}] line {line_no}: {line.strip()}")
            time.sleep(0.05)

def writer():
    name = threading.current_thread().name
    with open(OUTPUT_FILE, "w") as f:
        for line_no in range(1, 11):
            f.write(f"Line {line_no} written by {name}\n")
            with lock:
                print(f"[{name}] wrote line {line_no} to {OUTPUT_FILE}")
            time.sleep(0.05)

def logger():
    name = threading.current_thread().name
    for line_no in range(1, 11):
        with lock:
            print(f"[{name}] line {line_no}: log message")
        time.sleep(0.05)

threads = [
    threading.Thread(target=reader, name="Reader"),
    threading.Thread(target=writer, name="Writer"),
    threading.Thread(target=logger, name="Logger"),
]
for t in threads: t.start()
for t in threads: t.join()