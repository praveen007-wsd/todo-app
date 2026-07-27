# 📝 Simple To-Do List App

A beginner-friendly to-do list web app built with **Python (Flask)** for the
backend and **HTML/CSS** for the frontend.

## Features
- Add tasks
- Mark tasks as complete
- Delete tasks
- Clean, simple UI

## Project structure
```
todo-app/
├── app.py              # Flask backend (routes + logic)
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # The webpage
└── static/
    └── style.css        # Styling
```

## How to run it locally

1. Make sure you have Python 3 installed.
2. Open a terminal in this folder and install Flask:
   ```
   pip install -r requirements.txt
   ```
3. Run the app:
   ```
   python app.py
   ```
4. Open your browser to **http://127.0.0.1:5000**

## How to upload this to GitHub

Once you've created a GitHub account and a new repository (let's say it's
called `todo-app`), run these commands from inside this folder in your
terminal:

```bash
git init
git add .
git commit -m "Initial commit: to-do list app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/todo-app.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username. GitHub will prompt
you to log in (it may ask for a Personal Access Token instead of a password —
you can create one under GitHub Settings → Developer settings → Personal
access tokens).

## Ideas to extend this project
- Save tasks to a file or database so they don't disappear on restart
- Add due dates or priority levels
- Add user accounts so multiple people can have their own lists
- Deploy it live using a free service like Render or PythonAnywhere
