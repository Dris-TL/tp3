# Simple To-Do List (Very Basic Version)

tasks = []
completed = []

def add_task():
    name = input("Enter task: ")
    tasks.append(name)
    completed.append(False)
    print("Task added!\n")

def show_tasks():
    if len(tasks) == 0:
        print("No tasks.\n")
        return

    print("\nTo-Do List:")
    for i in range(len(tasks)):
        status = "Done" if completed[i] else "Not Done"
        print(i + 1, "-", tasks[i], "|", status)
    print()

def complete_task():
    show_tasks()
    if len(tasks) == 0:
        return
    try:
        n = int(input("Task number to complete: "))
        if 1 <= n <= len(tasks):
            completed[n-1] = True
            print("Task completed!\n")
        else:
            print("Invalid number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def delete_task():
    show_tasks()
    if len(tasks) == 0:
        return
    try:
        n = int(input("Task number to delete: "))
        if 1 <= n <= len(tasks):
            tasks.pop(n-1)
            completed.pop(n-1)
            print("Task deleted!\n")
        else:
            print("Invalid number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main Program Loop
while True:
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Wrong choice\n")