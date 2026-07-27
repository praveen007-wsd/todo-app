"""
A simple To-Do List web app built with Flask + HTML.

Run it with:
    python app.py

Then open http://127.0.0.1:5000 in your browser.
"""

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for tasks. Each task is a dict: {"text": str, "done": bool}
# NOTE: this resets every time you restart the app. That's fine for learning!
tasks = []


@app.route("/")
def index():
    """Show the to-do list."""
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    """Add a new task from the submitted form."""
    task_text = request.form.get("task", "").strip()
    if task_text:
        tasks.append({"text": task_text, "done": False})
    return redirect(url_for("index"))


@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    """Toggle a task's completed status."""
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = not tasks[task_id]["done"]
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    """Remove a task from the list."""
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
