# Personal Task and Priority Manager
# Commit 3: LOGIC_REFINEMENT

from pathlib import Path

tasks = []

history_file = Path(__file__).with_name("completed_tasks.txt")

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


def complete_task():
    if not tasks:
        print("No tasks available to complete.")
        return

    view_tasks()

    try:
        number = int(input("Enter the task number to complete: "))

        if number < 1 or number > len(tasks):
            print("Invalid task number.")
            return

        task = tasks[number - 1]

        with open(history_file, "a", encoding="utf-8") as file:
            file.write(task["name"] + "\n")

        tasks.pop(number - 1)

        print("Task completed and saved to history!")

    except ValueError:
        print("Please enter a valid number.")

    except OSError:
        print("Unable to save task history.")


def what_is_next():
    for task in tasks:
        if task["priority"] == 1:
            print("\n--- Recommended Next Task ---")
            print(f"{task['name']} - High Priority")
            return

    print("Great job! You have no high-priority tasks remaining. Keep up the good work!")


def main():
    while True:
        print("\n--- Personal Task Manager ---")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Complete a task")
        print("4. What is next?")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            what_is_next()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
