# Task Manager CLI

A command-line task management app built with Python. Demonstrates structured error handling with `try / except / else / finally`, input validation, and type hints.

## Features

- **Add tasks** with empty-input validation
- **View tasks** with numbered list display
- **Delete tasks** by number with range and type checking
- **Graceful exit** handling (menu quit and `Ctrl+C`)
- Comprehensive **error handling** at every user-input boundary

## Tech Stack

- Python 3.10+ (modern type hints: `list[str]`, `int | None`)
- pytest (unit tests)

## Run Locally

```bash
# Clone the repo
git clone https://github.com/Pr1nc3B33/MyToDoApp.git
cd MyToDoApp

# Run the app
python To_Do_App.py
```

## Run Tests

```bash
pip install pytest
python -m pytest -v
```

## Project Structure

```
├── To_Do_App.py          # Main application
├── tests/
│   └── test_To_Do_App.py # Unit tests (pytest + monkeypatch)
├── .gitignore
└── README.md
```
