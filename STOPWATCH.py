import time

def stopwatch():
    print("----- Simple Stopwatch -----")
    input("Press ENTER to start the stopwatch...")
    
    start_time = time.time()
    print("Stopwatch started! Press ENTER again to stop.")
    input()
    
    end_time = time.time()
    elapsed = end_time - start_time

    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)
    milliseconds = int((elapsed * 1000) % 1000)

    print("\n----- Time Recorded -----")
    print(f"Time: {minutes:02d}:{seconds:02d}:{milliseconds:03d}")
    print("-------------------------\n")

def main():
    while True:
        print("1. Start Stopwatch")
        print("2. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            stopwatch()
        elif choice == "2":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

main()
