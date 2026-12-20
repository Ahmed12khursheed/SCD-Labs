
def recover_system(checkpoint):
    print("\n[Recovery] Primary system failed!")
    print("[Recovery] Restoring last saved checkpoint...")

    # Restore state from the checkpoint
    state = checkpoint.copy()

    print("[Recovery] State restored successfully.")
    print("[Recovery] Backup processing started...")

    # Complete the remaining operations
    for i in range(state["processed"], 10):
        state["processed"] = i + 1
        state["total"] += (i + 1) * 10

        print(f"[Recovery] Processed item {i + 1}")

    return state
