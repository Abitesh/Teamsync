# TeamSync 

A simple team task manager built with Django.

TeamSync lets you track tasks for yourself or a small team: create tasks, set priority and due dates, mark them complete, and filter/sort them in a clean dashboard.

This is an MVP version focused on learning Django and building a real, usable backend project. Future versions will add APIs and real-time collaboration.

---

## Current Features (MVP)

- **Task CRUD**
  - Create, edit, and delete tasks
  - Fields: title, description, status, priority, due date, tags

- **Dashboard**
  - Table view of all tasks
  - Colored badges for status and priority
  - “Days left” column:
    - `X days` until due
    - `due today`
    - `overdue 😟` for late tasks

- **Completion tracking**
  - Checkbox per task to mark it as completed
  - Completed tasks are dimmed and struck-through
  - Optional filter to show only completed or only pending tasks

- **Filtering & Sorting**
  - Filter by:
    - Status (To Do / In Progress / Done)
    - Completion (Pending / Completed)
    - Due date ranges (overdue, this month, next month, past month, this year, etc.)
  - Sort by:
    - Title
    - Priority
    - Due date

- **Tags**
  - Simple `tags` text field for each task
  - Shown as pill-style labels in the table

---

## Tech Stack

- **Backend:** Django 6
- **Database:** SQLite (default)
- **Frontend:** HTML + CSS (no JS framework)
- **Language:** Python 3

---

## Setup & Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/Abitesh/TeamSync.git
cd TeamSync
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate      - For macOS 
# venv\Scripts\activate       - For Windows
```

### 3. Install dependencies

```bash
pip install django
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Run tests (optional but recommended)

```bash
python manage.py test
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open your browser at:

```text
http://127.0.0.1:8000/
```

You should see the TeamSync dashboard with filters at the top and the task table below.

---

## How It Works 

### Task Model

Each task has:

- Title
- Description (optional)
- Status (`To Do`, `In Progress`, `Done`)
- Priority (`Low`, `Medium`, `High`)
- Due date (optional)
- Completed flag (for checkbox)
- Tags (simple label, e.g., `study`, `project`)
- Created / updated timestamps

### Views

- **Task list:** shows all tasks with filters, sorting, and “days left” / “overdue” badges.
- **Task detail:** single task page with fields and edit/delete options.
- **Task create/edit:** uses a Django `ModelForm` for creating/updating tasks.
- **Toggle complete:** small POST view that flips the `completed` flag and sets status to `Done` when checked.

All views are function-based, similar to the style used in popular Django beginner tutorials.

---

## Current Status

- ✅ MVP complete and working locally
- ✅ Basic UI with HTML/CSS and a Notion-like task table
- ✅ Unit tests for core flows (model + create/list views)
- 🚧 No APIs or real-time features yet
- 🚧 No authentication / multi-user support yet

This version is intentionally simple and focused on core CRUD, filters, and UI.

---

## Planned Future Improvements

These are the next steps planned for TeamSync:

- **REST API**
  - Task CRUD endpoints (Django REST Framework)
  - Filter/sort via query parameters
  - Authenticated endpoints for user-specific tasks

- **Real-time updates**
  - Live task updates using Django Channels and WebSockets
  - Auto-refresh task list when a task is created/updated elsewhere

- **Background notifications**
  - Celery + Redis for background jobs
  - “Due soon” reminders
  - Optional email / in-app notifications

- **User accounts**
  - Login/signup
  - Each user sees only their own tasks or team workspace

- **Deployment**
  - Docker setup for local + production
  - Deploy to a cloud platform (Railway / Render / similar)

---

## Disclaimer

TeamSync is a learning project.  
It is not optimized for production use yet, but it is a solid base for experimenting with Django, REST APIs, real-time features, and background tasks.
