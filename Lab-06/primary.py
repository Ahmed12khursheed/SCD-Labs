
import random


def process_data(state):
    print("\n[Primary] Processing started...")

    for i in range(state["processed"], 10):
        # Simulate an unexpected failure
        if random.random() < 0.3:
            raise RuntimeError("Primary processing module crashed!")

        state["processed"] = i + 1
        state["total"] += (i + 1) * 10

        print(f"[Primary] Processed item {i + 1}")

    return state
