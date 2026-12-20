
import primary
import recovery


def main():
    # Initial system state
    state = {
        "processed": 0,
        "total": 0
    }

    # Save initial checkpoint
    checkpoint = state.copy()

    print("=== Fault-Tolerant System Started ===")

    try:
        # Run primary processing
        state = primary.process_data(state)

    except RuntimeError as error:
        print(f"\n[Main] Error detected: {error}")

        # Transfer control to recovery module
        state = recovery.recover_system(checkpoint)

    print("\n=== System Completed ===")
    print("Total items processed:", state["processed"])
    print("Final result:", state["total"])


if __name__ == "__main__":
    main()
