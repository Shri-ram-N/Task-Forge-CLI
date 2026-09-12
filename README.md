# Task Forge 🚀

A Python-based command-line Task Management application that helps users organize, track, and manage their daily tasks through an interactive terminal interface.

## 📌 Project Description

Task Forge is a CLI-based task management system developed using Python.  
Instead of traditional command-based input, the application uses an interactive menu system powered by **InquirerPy**, allowing users to navigate options using keyboard controls.

The application supports task creation, viewing, searching, updating, and deletion with task filtering capabilities.

---

## ✨ Features

- ✅ Add new tasks
- ✅ View all tasks
- ✅ Search tasks
- ✅ Search by category
- ✅ Search by priority
- ✅ View pending tasks
- ✅ Update task status
- ✅ Delete tasks
- ✅ Generate custom date reports
- ✅ Interactive terminal menu navigation

---

## 🛠️ Technologies Used

- **Python**
- **InquirerPy** - Interactive terminal menus
- **datetime module** - Date handling
- **File Handling** - Data storage
- **Virtual Environment (venv)** - Dependency management

---

## 📂 Project Structure

```
Task_Forge/
│
├── main.py              # Application entry point
├── authentication.py    # User registration & login (hashing, credential checks)
├── task_manager.py      # Task-related operations
├── summary.py           # Dashboard summary & progress stats
├── file_handler.py      # Reading and writing task data
├── report_manager.py    # Report generation
├── validation.py        # Input validation functions
├── menu.py              # Handles menu selection with InquirerPy
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation
│
├── users/               # Per-user task data files (username-userid.txt)
├── users_auth/          # Stores hashed credentials (users.txt)
└── reports/             # Generated custom date-range reports, per user
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <repository-url>
```

Move into the project folder:

```bash
cd Task_Forge
```

---

### 2. Create a virtual environment

```bash
python -m venv .venv
```

---

### 3. Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

---

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Run the application

```bash
python main.py
```

---

## 📦 Dependencies

The project uses:

```
InquirerPy==0.3.4
pfzy==0.3.4
prompt_toolkit==3.0.52
wcwidth==0.2.13
```

---

## 🎮 Usage

After running the application:

```
? Choose the option:

> Add Task
  View Task
  Search Task
  Search Category
  Search Priority
  Show Pending Tasks
  Update Task Status
  Delete Task
  Custom Date Report
```

Use arrow keys to navigate and press Enter to select an option.

---

## 🔮 Future Improvements

- Add database support using MySQL/PostgreSQL
- Add user authentication
- Build REST APIs using Flask/FastAPI
- Add GUI/Web interface
- Add task reminders and notifications
- Convert into a full-stack application

---

## 📚 Learning Outcomes

Through this project, I learned:

- Python project structure
- File handling
- Exception handling
- Modular programming
- Dependency management using virtual environments
- Third-party library integration
- Creating interactive CLI applications

---

## 👨‍💻 Author

SHRI RAM N