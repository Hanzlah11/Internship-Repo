# This keeps tracks of all tasks
tasks = list()
completed_tasks = list()

print('=== WELCOME TO TO-DO APP 2021 ===')

running = True

while running:
    print("--- Please Select One of the options Below ---")
    print("OPTIONS: ")
    print("1. Add Task")
    print("2. Mark Task as Completed")
    print("3. View Pending Tasks")
    print("4. Delete a Task")
    print("5. View Completed Tasks")
    print("6. Exit")
    choice = input("Your choice --> ")

    if choice == '6':
        running = False

    elif choice == '1':
        task = input("\nEnter The Task: ")
        tasks.append(task)
        print(f"Task: ({task}) added successfully")

    elif choice == '2':
        if not tasks:
            print("No pending tasks")
        else:
            print("\nSelect which task to mark as completed: ")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            try:
                choice_1 = int(input("Your choice --> "))
                if choice_1 > len(tasks) or choice_1 <= 0:
                    print("Invalid Entry, try again")
                else:
                    task = tasks.pop(choice_1 - 1)
                    completed_tasks.append(task)
                    print(f"Task: ({task}) marked as completed successfully")
            except ValueError:
                print("Invalid Entry, try again")

    elif choice == '3':
        print("\n=== PENDING TASKS ===")
        for i, task in enumerate(tasks, start=1):
            print(f"Task.No {i}: {task}")

        all_tasks_len = len(tasks) + len(completed_tasks)
        if all_tasks_len == 0:
            print("No Pending Tasks yet")
        else:
            completed_tasks_len = len(completed_tasks)
            completed_ratio = int((completed_tasks_len / all_tasks_len) * 100)
            remaining_ratio = 100 - completed_ratio

            print("\nPROGRESS BAR: ")
            print("[", end="")
            print("#" * completed_ratio, end="")
            print("*" * remaining_ratio, end="")
            print("]", end=" ")
            print(f"{completed_ratio}% ")
            print(f"Tasks completed: {completed_tasks_len} / {all_tasks_len}")

    elif choice == '4':
        if not tasks:
            print("No pending tasks")
        else:
            print("\nSelect which task you want to delete: ")
            for i, task in enumerate(tasks, start=1):
                print(f"Task.No {i}: {task}")

            try:
                choice_2 = int(input("Your choice --> "))
                if choice_2 > len(tasks) or choice_2 <= 0:
                    print("Invalid Entry, try again")
                else:
                    task = tasks.pop(choice_2 - 1)
                    print(f"Task: ({task}) removed successfully")
            except ValueError:
                print("Invalid Entry, try again")

    elif choice == '5':
        if not completed_tasks:
            print("No tasks completed yet")
        else:
            print("\n=== COMPLETED TASKS ===")
            for i, task in enumerate(completed_tasks, start=1):
                print(f"Task.No {i}: {task}")
    else:
        print("Invalid Entry, try again")


print("\n=== Thank you for using our Service, please come back soon ===\n")

        




