import json

def read_data():
    try:
        with open("data.json", "r") as file:
            return json.load(file)
    except:
        return []

def write_data(tasks):
    with open("data.json", "w") as file:
        json.dump(tasks, file, indent=4)

def add_task():
    task_name = input("Enter the task name: ")

    tasks = read_data()

    new_task = {
        "task": task_name,
        "status": "Pending"
    }

    tasks.append(new_task)
    write_data(tasks)

    print("Task Added")

def view_task():
    tasks = read_data()

    if len(tasks) == 0:
        print("No Tasks Available")
    else:
        print("\n                      TASK LIST               ")

        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]['task']} - {tasks[i]['status']}")

def complete_task():
    tasks = read_data()

    if len(tasks) == 0:
        print("No Tasks Available")
        return

    view_task()

    try:
        task_number = int(input("Enter task number: "))

        if task_number < 1 or task_number > len(tasks):
            print("Invalid Task Number")
            return

        tasks[task_number - 1]["status"] = "Completed"
        write_data(tasks)

        print("Task Completed Successfully")

    except ValueError:
        print("Please enter a valid number")

def delete_task():
    tasks = read_data()

    if len(tasks) == 0:
        print("No Tasks Available")
        return

    view_task()

    try:
        task_number = int(input("Enter task number: "))

        if task_number < 1 or task_number > len(tasks):
            print("Invalid Task Number")
            return

        tasks.pop(task_number - 1)
        write_data(tasks)

        print("Task Deleted Successfully")

    except ValueError:
        print("Please enter a valid number")