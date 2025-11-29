import json
import os

# File to store tasks
TASKS_FILE = 'tasks_data.json'

def load_tasks():
    """Loads tasks from the JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """Saves the list of tasks to the JSON file."""
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file, indent=4)

def add_task(title, description):
    """Adds a new task."""
    tasks = load_tasks()
    # Auto-generate ID based on the last task's ID or 1 if empty
    new_id = tasks[-1]['task_id'] + 1 if tasks else 1
    new_task = {
        'task_id': new_id,
        'title': title,
        'description': description,
        'status': 'Pending'
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task '{title}' added successfully with ID {new_id}.")

def view_tasks():
    """Displays all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- All Tasks ---")
    for task in tasks:
        print(f"ID: {task['task_id']} | Title: {task['title']} | Status: {task['status']}")
        print(f"Description: {task['description']}")
        print("-" * 20)

def update_task_status(task_id):
    """Updates the status of a task to 'Completed'."""
    tasks = load_tasks()
    found = False
    for task in tasks:
        if task['task_id'] == task_id:
            task['status'] = 'Completed'
            found = True
            break
    
    if found:
        save_tasks(tasks)
        print(f"Task ID {task_id} marked as Completed.")
    else:
        print(f"Task ID {task_id} not found.")

def delete_task(task_id):
    """Deletes a task by its ID."""
    tasks = load_tasks()
    initial_count = len(tasks)
    tasks = [task for task in tasks if task['task_id'] != task_id]
    
    if len(tasks) < initial_count:
        save_tasks(tasks)
        print(f"Task ID {task_id} deleted.")
    else:
        print(f"Task ID {task_id} not found.")

# Demonstration
if __name__ == "__main__":
    print("--- Data Handling Demo ---")
    # Reset file for demo
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)

    add_task("Learn Python", "Complete the Python basics tutorial.")
    add_task("Do Laundry", "Wash white clothes.")
    view_tasks()
    update_task_status(1)
    view_tasks()
    delete_task(2)
    view_tasks()
