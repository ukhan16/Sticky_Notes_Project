# Sticky Notes Django App

A simple Django notes app with user authentication (register/login) and CRUD for notes.

## Requirements

- Python 3.10+
- pip

## Setup

### 1. Create and activate a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install django
```

### 3. Apply migrations

```bash
python manage.py migrate
```

### 4. Run the development server

```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Useful URLs

- Login: http://127.0.0.1:8000/login/
- Register: http://127.0.0.1:8000/register/
- Notes: http://127.0.0.1:8000/notes/

## Optional

Create an admin user:

```bash
python manage.py createsuperuser
```

Then open: http://127.0.0.1:8000/admin/
