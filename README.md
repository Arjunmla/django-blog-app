# Django Blog Application

A responsive blog web application developed using Python and Django. This application allows users to register, log in, create blog posts, manage their content, and explore blogs through a clean and user-friendly interface.

## About the Project

Django Blog Application is a full-stack web development project created to learn and practice Django web development, database management, user authentication, and CRUD operations.

The application provides a platform for users to share their thoughts and articles through blog posts.

## Features

- User Registration and Login
- User Logout
- Create New Blog Posts
- View All Blog Posts
- Read Blog Details
- Update Existing Blog Posts
- Delete Blog Posts
- Blog Categories
- User Dashboard
- User Profile Management
- Profile Picture Upload
- Responsive User Interface

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- Bootstrap 5
- SQLite

## Project Structure

```text
django-blog-app/
│
├── blogapp/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── blogproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/Arjunmla/django-blog-app.git
```

### 2. Navigate to the Project Folder

```bash
cd django-blog-app
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## How to Use

1. Register a new user account.
2. Log in to the application.
3. Explore available blog posts.
4. Create a new blog post.
5. Read blog details.
6. Edit or delete your blog posts.
7. Update your profile information.

## Screenshots

Screenshots of the application can be added here to demonstrate the user interface and functionality.

## Learning Outcomes

- Understanding Django project and app structure
- Implementing user authentication
- Performing CRUD operations
- Working with Django models and forms
- Managing static and media files
- Building responsive web pages using Bootstrap

## Author

**Arjun M.**

GitHub: Arjunmla

## Project Repository

Django Blog Application