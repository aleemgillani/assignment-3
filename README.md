# Task Manager

A simple Flask-based Task Management System for managing tasks with CRUD operations.

## Features

- ✅ Add new tasks
- 📋 View all tasks
- ✏️ Update task descriptions and status
- 🗑️ Delete tasks
- 💾 Persistent storage using JSON

## Project Structure

```
task_manager/
├── app.py                      # Main Flask application
├── logic_data_handling.py      # Data handling logic
├── logic_exceptions.py         # Custom exception handling
├── logic_oop.py               # OOP implementation
├── tasks.json                 # Task data storage
├── templates/                 # HTML templates
│   ├── index.html
│   ├── add.html
│   ├── tasks.html
│   ├── update.html
│   └── delete.html
└── static/                    # CSS and static files
    └── style.css
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/assignment-3.git
cd assignment-3
```

2. Create and activate virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate  # On Windows
source venv/bin/activate  # On Linux/Mac
```

3. Install dependencies:
```bash
pip install flask
```

## Running the Application

1. Navigate to the project directory
2. Activate the virtual environment:
```bash
.\venv\Scripts\activate
```

3. Run the Flask application:
```bash
python app.py
```

4. Open your browser and go to:
```
http://127.0.0.1:5000
```

## Usage

- **Home Page**: Navigate to different sections
- **Add Task**: Create new tasks with title and description
- **View Tasks**: See all tasks with their status
- **Update Task**: Find a task by ID and update its description or mark as completed
- **Delete Task**: Remove tasks by ID

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS
- **Storage**: JSON file-based storage
- **Template Engine**: Jinja2

## Assignment Details

This project is part of Assignment 3 for Full Stack Development course, demonstrating:
- Python OOP concepts
- Data handling with JSON
- Exception handling
- Flask web framework
- CRUD operations
- Template rendering
- Routing and form handling

## License

This project is created for educational purposes.
