# Social DB Manager — Flask Web App

A full-stack web application to manage a `social_media` MySQL database with Users, Profiles, and Posts.

---

## Project Structure

```
my_flask_app/
├── app.py              ← Main Flask routes (all CRUD)
├── config.py           ← MySQL connection
├── requirements.txt
├── setup_db.sql        ← Run once to create tables + seed data
├── templates/
│   ├── base.html       ← Shared layout + sidebar nav
│   ├── index.html      ← Dashboard with stats
│   ├── users.html      ← Users CRUD (add, edit, delete)
│   ├── profiles.html   ← Profiles CRUD
│   ├── posts.html      ← Posts CRUD
│   └── joined.html     ← SQL JOIN view
└── static/
    ├── css/style.css
    └── js/main.js
```

---

## Setup Instructions

### 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up MySQL database

Open MySQL and run:

```bash
mysql -u root -p < setup_db.sql
```

Or paste the contents of `setup_db.sql` into MySQL Workbench.

### 4. Configure your database credentials

Edit `config.py` if your MySQL credentials differ:

```python
password="your_password"   # change if needed
```

### 5. Run the app

```bash
python app.py
```

Open browser at: **http://127.0.0.1:5000/**

---

## Features

| Page | Features |
|------|----------|
| Dashboard | Stats: user/profile/post counts, total likes |
| Users | Add, inline-edit, delete users |
| Profiles | Add profile (user_id + age + city), delete |
| Posts | Add post (user + content + likes), delete |
| Joined View | LEFT JOIN across all 3 tables |

- Flash messages for all actions (auto-dismiss)
- Delete confirmation dialogs
- Cascade deletes (delete user → removes profile + posts)
"# Flash-app" 
