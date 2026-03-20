# 📝 Blog Project

A fully functional blog web application built with Django. This project allows users to create, edit, and publish blog posts with categories and authentication.

---

## 🚀 Features

* 🧑‍💻 User Authentication (Login / Register / Logout)
* ✍️ Create, Edit, Delete Blog Posts
* 📂 Category-based Post Organization
* 📝 Draft & Published Status
* 🔍 Search Functionality (optional)
* 📅 Timestamps (Created / Updated)
* 💬 Comment System (optional)

---

## 🛠️ Tech Stack

* **Backend:** Django, Python
* **Frontend:** HTML, CSS, Bootstrap (or Tailwind)
* **Database:** SQLite (default) / PostgreSQL
* **Others:** Django Crispy Forms

---


## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/blog-project.git
cd blog-project
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # For Linux/Mac
venv\Scripts\activate      # For Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply migrations

```bash
python manage.py migrate
```

### 5️⃣ Create superuser

```bash
python manage.py createsuperuser
```

### 6️⃣ Run server

```bash
python manage.py runserver
```

---

## 🌐 Usage

* Visit: `http://127.0.0.1:8000/`
* Admin Panel: `http://127.0.0.1:8000/admin/`

---


## 🤝 Contributing

Contributions are welcome! Feel free to fork this repo and submit a pull request.

---
