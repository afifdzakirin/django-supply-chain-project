# Django Supply and Procurement System

A Django web application for recording items and managing purchase requisitions, quotations, purchase orders, and reports.

## Assignment and purpose

The coursework asks for a web-based supply/procurement workflow. This project models the records used to request items, prepare quotations, submit purchase orders, and review procurement information.

## Main features

- Maintain item records.
- Create and view purchase requisitions and their requested items.
- Create and view quotations and quoted items.
- Submit and review purchase orders and their line items.
- Generate procurement reports.

The Django project is in `GROUP 3/myproject/`; its apps separate the requisition, quotation, order, item, and reporting workflows. A SQLite database file is included.

## Technology

- Python 3
- Django 4.1.4
- SQLite
- Django templates and the built-in development server

## Run locally

From the repository root on Windows:

```powershell
cd "GROUP 3\myproject"
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django==4.1.4
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser. Create or configure a local Django account if a workflow requires signing in; do not assume production credentials are available in this repository.
