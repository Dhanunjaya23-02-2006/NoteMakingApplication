Smart Notes – Django Web Application

Smart Notes is a full-stack web application built using Django that allows users to securely create, manage, and share personal notes online. The project demonstrates real-world implementation of authentication, CRUD operations, access control, and clean project structuring using Django’s MVT architecture.

🚀 Features

🔐 User Authentication (Signup, Login, Logout)

📝 Create, Read, Update, Delete (CRUD) Notes

🔒 Public & Private Notes Visibility

❤️ Like Functionality for Notes

👤 User-based Access Control (Only owners can edit/delete)

🎨 Clean UI with Django Templates

🧩 Class-Based Views Implementation

🛠️ Tech Stack

Backend: Django (Python)

Database: SQLite

Frontend: HTML, CSS (Django Templates)

Authentication: Django Built-in User Model

Architecture: MVT (Model-View-Template)

📂 Project Structure
smartnotes/
│── home/           # Authentication & landing pages
│── notes/          # Notes CRUD functionality
│── static/         # CSS files
│── templates/      # HTML templates
│── db.sqlite3
│── manage.py
⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/smart-notes.git
cd smart-notes
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run Migrations
python manage.py migrate
5️⃣ Run the Server
python manage.py runserver

Open:

http://127.0.0.1:8000/
🎯 Learning Outcomes

Django Project Structure

Authentication & Authorization

Class-Based Views

Model Relationships

Form Handling & Validation

CRUD Implementation

Access Control using Mixins

📌 Future Improvements

REST API using Django REST Framework

Search & Filter Notes

Rich Text Editor

Deployment on AWS / Render

👨‍💻 Author

Ambati Dhanunjaya
Aspiring Python & DevOps Engineer

If you want, I can also give:

🔥 A more advanced README with badges

🌍 Deployment guide (Render / AWS)

📸 Add screenshot section template

⭐ Professional GitHub bio description
