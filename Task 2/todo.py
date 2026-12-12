tasks = []

# Load tasks if tasks.txt already exists
try:
    with open("tasks.txt", "r") as f:
        for line in f:
            tasks.append(line.strip())
except FileNotFoundError:
    pass

while True:
    print("\n1. View  2. Add  3. Remove  4. Exit")
    choice = input("Choose (1-4): ")

    if choice == "1":
        for i in range(len(tasks)):
            print(i + 1, tasks[i])

    elif choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        with open("tasks.txt", "w") as f:
            for t in tasks:
                f.write(t + "\n")

    elif choice == "3":
        num = int(input("Task number to remove: "))
        tasks.pop(num - 1)
        with open("tasks.txt", "w") as f:
            for t in tasks:
                f.write(t + "\n")

    elif choice == "4":
        break