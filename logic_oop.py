class Task:
    def __init__(self, task_id, title, description, status='Pending'):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = status

    def mark_completed(self):
        """Marks the task as completed."""
        self.status = 'Completed'
        print(f"Task '{self.title}' marked as completed.")

    def update_description(self, new_desc):
        """Updates the description of the task."""
        self.description = new_desc
        print(f"Description for task '{self.title}' updated.")

    def display_task_info(self):
        """Displays the task details."""
        print(f"[{self.task_id}] {self.title} - {self.status}")
        print(f"    Description: {self.description}")

# Demonstration
if __name__ == "__main__":
    print("--- OOP Task Demo ---")
    # Creating multiple Task objects
    task1 = Task(1, "Buy Groceries", "Milk, Eggs, Bread")
    task2 = Task(2, "Study Flask", "Read the official documentation")

    # Calling methods
    task1.display_task_info()
    task2.display_task_info()

    print("\nUpdating Task 1...")
    task1.mark_completed()
    task1.display_task_info()

    print("\nUpdating Task 2...")
    task2.update_description("Read the official documentation and build a demo app")
    task2.display_task_info()
