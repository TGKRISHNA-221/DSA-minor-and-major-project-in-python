
def read_tasks():
    try:
        with open("TODO list", "r") as f:
            tasks = []
            for line in f:
                clean_line = line.strip()
                if clean_line:
                    tasks.append(clean_line)
            return tasks

    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("TODO list", "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks():
    tasks = read_tasks()
    if not tasks:
        print("\n Your TODO list is empty! Add something to get started.\n")
    else:
        print("\n  Your Current TODO List:")
        for i, task in enumerate(tasks, start=1):
            print(f" {i}. {task}")

def add_task():
    tasks = read_tasks()
    print("please enter the new task depending on the dead line or on the priority")
    task = input(" Enter a new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print(f"Task '{task}' added successfully!\n")
    else:
        print("Task cannot be empty. Try again.\n")

def remove_task():
    tasks = read_tasks()
    if not tasks:
        print("\n No tasks to remove. Your TODO list is empty.\n")
    else:
        print("\nCurrent TODO List:")
        for i, task in enumerate(tasks, start=1):
            print(f" {i}. {task}")
        confirm = input(f"Do you want to remove the next task '{tasks[0]}'? (y/n): ").lower()
        if confirm == 'y':
            removed = tasks.pop(0)
            save_tasks(tasks)
            print(f"Task '{removed}' removed from the list!\n")
        else:
            print("Removal cancelled.\n")

def main():
    print(" ------Your TODO List -------  ")

    while True:
        print("Choose an action:")
        print(" 1. Add Task")
        print(" 2. View Tasks")
        print(" 3. Remove Next Task")
        print(" 4. Exit")

        choice = input(" Enter your choice (1-4): ").strip()

        if choice == '1':
            add_task()
        elif choice == '2':
            show_tasks()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            print("\n Exiting TODO List. Stay organized and productive!\n")
            break
        else:
            print(" Invalid choice! Please choose between 1–4.\n")

main()


