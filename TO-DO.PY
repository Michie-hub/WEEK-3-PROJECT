import sys

tasks = []

def show_menu():
    print("\n--- To-Do CLI App ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "done": False})
    print(f"Task '{task}' added!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nYour Tasks:")
    for i, t in enumerate(tasks, start=1):
        status = "✔️" if t["done"] else "❌"
        print(f"{i}. {t['task']} [{status}]")

def mark_done():
    view_tasks()
    try:
        choice = int(input("Enter task number to mark as done: "))
        tasks[choice-1]["done"] = True
        print("Task marked as done!")
    except (ValueError, IndexError):
        print("Invalid choice.")

def delete_task():
    view_tasks()
    try:
        choice = int(input("Enter task number to delete: "))
        removed = tasks.pop(choice-1)
        print(f"Task '{removed['task']}' deleted!")
    except (ValueError, IndexError):
        print("Invalid choice.")

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()
