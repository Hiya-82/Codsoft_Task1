# TASK 1- To-Do List Application (CLI)
tasks = []

def show_menu():
    print("--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Task as Completed")
    print("5. Delete Task")
    print("6. Exit")

def add_task():
    task = input("Enter task name: ")
    tasks.append({"task": task, "status": "Pending"})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t['task']} - {t['status']}")

def update_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to update: "))
        tasks[task_no - 1]["task"] = input("Enter new task name: ")
        print("Task updated successfully!")
    except:
        print("Invalid task number.")

def complete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to mark as completed: "))
        tasks[task_no - 1]["status"] = "Completed"
        print("Task marked as completed!")
    except:
        print("Invalid task number.")

def delete_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to delete: "))
        tasks.pop(task_no - 1)
        print("Task deleted successfully!")
    except:
        print("Invalid task number.")

# Main Program
while True:
    show_menu()
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        complete_task()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        print("Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
