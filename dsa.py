
SIZE = 5

# Linear Queue
queue = []
front = 0

# Circular Queue
cqueue = []
cfront = 0


# Add job to Linear Queue
def addJob():
    if len(queue) == SIZE:
        print("\nLinear Queue is Full!")
        return

    jobID = int(input("Enter Job ID: "))
    fileName = input("Enter File Name: ")

    queue.append({"jobID": jobID, "fileName": fileName})

    print("\nPrint Job Added Successfully!")


# Print job from Linear Queue
def printJob():
    global front

    if front >= len(queue):
        print("\nNo Print Jobs Available!")
        return

    job = queue[front]

    print("\nPrinting Job ID:", job["jobID"])
    print("File Name:", job["fileName"])
    print("Print Completed Successfully!")

    front += 1

    if front == len(queue):
        queue.clear()
        front = 0


# Display Linear Queue
def displayQueue():
    if front >= len(queue):
        print("\nQueue is Empty!")
        return

    print("\n--- Linear Print Queue ---")

    for job in queue[front:]:
        print("Job ID:", job["jobID"],
              "| File:", job["fileName"])


# Add job to Circular Queue
def addCircularJob():
    if len(cqueue) == SIZE:
        print("\nCircular Queue is Full!")
        return

    jobID = int(input("Enter Job ID: "))
    fileName = input("Enter File Name: ")

    cqueue.append({
        "jobID": jobID,
        "fileName": fileName
    })

    print("\nJob Added to Circular Queue!")


# Print job from Circular Queue
def printCircularJob():
    if not cqueue:
        print("\nCircular Queue is Empty!")
        return

    job = cqueue.pop(0)

    print("\nPrinting Job ID:", job["jobID"])
    print("File Name:", job["fileName"])
    print("Print Completed Successfully!")


# Display Circular Queue
def displayCircularQueue():
    if not cqueue:
        print("\nCircular Queue is Empty!")
        return

    print("\n--- Circular Print Queue ---")

    for job in cqueue:
        print("Job ID:", job["jobID"],
              "| File:", job["fileName"])


# Main Function
def main():
    while True:
        print("\n\n================================")
        print(" PRINTER JOB SCHEDULING SYSTEM")
        print("================================")
        print("1. Add Print Job (Linear Queue)")
        print("2. Print Job (Linear Queue)")
        print("3. Display Linear Queue")
        print("4. Add Print Job (Circular Queue)")
        print("5. Print Job (Circular Queue)")
        print("6. Display Circular Queue")
        print("7. Exit")

        try:
            choice = int(input("\nEnter Your Choice: "))
        except ValueError:
            print("\nPlease Enter a Valid Number!")
            continue

        if choice == 1:
            addJob()

        elif choice == 2:
            printJob()

        elif choice == 3:
            displayQueue()

        elif choice == 4:
            addCircularJob()

        elif choice == 5:
            printCircularJob()

        elif choice == 6:
            displayCircularQueue()

        elif choice == 7:
            print("\nThank You for Using Printer System!")
            break

        else:
            print("\nInvalid Choice! Try Again.")


if __name__ == "__main__":
    main()
