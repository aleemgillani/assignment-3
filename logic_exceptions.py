import json
import os

TASKS_FILE = 'tasks_data_exceptions.json'

def load_tasks_safe():
    """Loads tasks with exception handling for missing file or invalid JSON."""
    try:
        with open(TASKS_FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: The tasks file was not found. Returning empty list.")
        return []
    except json.JSONDecodeError:
        print("Error: The file contains invalid JSON. Returning empty list.")
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []

def get_task_by_id(tasks, task_id):
    """Retrieves a task by ID with error handling."""
    try:
        # Simulate potential type error if task_id is not int
        if not isinstance(task_id, int):
            raise ValueError("Task ID must be an integer.")
        
        for task in tasks:
            if task.get('task_id') == task_id:
                return task
        print(f"Task with ID {task_id} not found.")
        return None
    except ValueError as ve:
        print(f"Input Error: {ve}")
        return None

# Demonstration
if __name__ == "__main__":
    print("--- Exception Handling Demo ---")
    
    # 1. Missing JSON file
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
    print("Attempting to load missing file:")
    tasks = load_tasks_safe()

    # 2. Invalid JSON structure
    with open(TASKS_FILE, 'w') as f:
        f.write("{ invalid json }")
    print("\nAttempting to load invalid JSON file:")
    tasks = load_tasks_safe()

    # 3. Invalid task ID operations
    sample_tasks = [{'task_id': 1, 'title': 'Test', 'status': 'Pending'}]
    print("\nAttempting to get task with invalid ID type:")
    get_task_by_id(sample_tasks, "one")
    
    print("\nAttempting to get non-existent task:")
    get_task_by_id(sample_tasks, 99)

    # Cleanup
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
