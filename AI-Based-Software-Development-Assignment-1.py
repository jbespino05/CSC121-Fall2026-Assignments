# Personal Task and Priority Manager
# Commit 1: AI_BASE_BUILD

tasks = []

priorities = {
    1: "High",
    2: "Medium",
    3: "Low"
}


def add_task():
    name = input("Enter task name: ").strip()

    if not name:
        print("Task name cannot be empty.")
        return

    try:
        priority = int(input("Enter priority (1-3): "))

        if priority not in priorities:
            print("Invalid priority. Please enter 1, 2, or 3.")
            return

        task = {
            "name": name,
            "priority": priority
        }

        tasks.append(task)
        print("Task added successfully!")

    except ValueError:
        print("Please enter a valid number.")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- Current Tasks ---")

    for index, task in enumerate(tasks, start=1):
        name = task["name"]
        priority = priorities[task["priority"]]

        print(f"{index}. {name} - {priority} Priority")


def main():
    while True:
        print("\n--- Personal Task Manager ---")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
