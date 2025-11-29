from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
TASKS_FILE = 'tasks.json'

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as file:
        json.dump(tasks, file, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        tasks = load_tasks()
        new_id = tasks[-1]['task_id'] + 1 if tasks else 1
        new_task = {
            'task_id': new_id,
            'title': title,
            'description': description,
            'status': 'Pending'
        }
        tasks.append(new_task)
        save_tasks(tasks)
        return redirect(url_for('view_tasks'))
    return render_template('add.html')

@app.route('/tasks')
def view_tasks():
    tasks = load_tasks()
    return render_template('tasks.html', tasks=tasks)

@app.route('/update', methods=['GET', 'POST'])
def update_task():
    message = None
    task_to_update = None
    
    if request.method == 'POST':
        if 'find_id' in request.form:
            task_id = int(request.form['task_id'])
            tasks = load_tasks()
            for task in tasks:
                if task['task_id'] == task_id:
                    task_to_update = task
                    break
            if not task_to_update:
                message = "Task not found."
        elif 'update_task' in request.form:
            task_id = int(request.form['task_id'])
            new_desc = request.form['description']
            mark_completed = 'completed' in request.form
            
            tasks = load_tasks()
            for task in tasks:
                if task['task_id'] == task_id:
                    task['description'] = new_desc
                    if mark_completed:
                        task['status'] = 'Completed'
                    break
            save_tasks(tasks)
            return redirect(url_for('view_tasks'))
            
    return render_template('update.html', task=task_to_update, message=message)

@app.route('/delete', methods=['GET', 'POST'])
def delete_task():
    message = None
    if request.method == 'POST':
        task_id = int(request.form['task_id'])
        tasks = load_tasks()
        initial_count = len(tasks)
        tasks = [task for task in tasks if task['task_id'] != task_id]
        
        if len(tasks) < initial_count:
            save_tasks(tasks)
            return redirect(url_for('view_tasks'))
        else:
            message = "Task not found."
            
    return render_template('delete.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)
