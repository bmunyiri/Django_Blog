# Django Blog

A clean, modular blog application built from scratch with Django. It features a custom-styled frontend for reading posts and a full authoring workflow powered by the Django Admin, backed by an automated test suite.

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

## Overview

**Django Blog** is a solo-built content publishing application that demonstrates clean Django architecture and best practices. Authors and administrators can create, edit, and manage posts through the Django Admin interface, while readers get a distraction-free, responsive homepage and dedicated post detail views. We now have two types of pages: a homepage that lists all blog posts and a detail page for each blog post containing its primary key in the URL. One can create, edit, or delete content using the Django admin, which can display a list of all posts on the homepage and individual pages for each post. Looked at static files for the first time and added some styling with CSS.best practice of using  get_absolute_url in our templates and made substantial progress on our test suite.
Implemented tests to check that:
• expected URLs exist and return a 200 status code
• URL names work and return a 200 status code
• the correct template name is used
• the correct template content is outputted

## Key Features

- **Full Post Lifecycle via Django Admin:** Create, edit, and delete blog posts with author attribution and structured metadata.
- **Clean URL Routing with `get_absolute_url`:** Canonical URLs are resolved dynamically using Django's `reverse()` pattern via `get_absolute_url()` on the model—avoiding hardcoded links in templates.
- **Custom Frontend & Static Asset Pipeline:** Modular templates (`base.html`, `home.html`) with dedicated static CSS organisation (`static/blog_1/css/styles.css`).
- **User & Author Management:** Integrated Django authentication and user administration supporting multiple authors.
- **Automated Test Suite:** Model, view, and URL routing tests included to verify core application behaviour.
- **Environment Configuration:** Sensitive settings managed via environment variables (`.env`).

## Screenshots

| Blog Homepage & Post Detail | Django Admin — Posts |
| :---: | :---: |
| ![Homepage](screenshots/blog_1_home_page.png) | ![Admin Posts](screenshots/blog_1_blogs_page.png) |

| Django Admin — User Management | Project Structure |
| :---: | :---: |
| ![Admin Users](screenshots/blog_1_users_as_authors.png) | ![VS Code](screenshots/file_structure.png) |

| Django — Single Post | Project Test |
| :---: | :---: |
| ![Single Post](screenshots/get_single_post.png) | ![VS Code](screenshots/test2.png) |

| Django  — Edit Button | Delete Button |
| :---: | :---: |
| ![Edit Post](screenshots/Blog_Page_with_Edit_Button.png) | ![Delete Post](screenshots/Blog_Delete_Post.png) |

| Django  — New Post Button | Login Page |
| :---: | :---: |
| ![New Post Button](screenshots/Homepage_with_New_Button.png) | ![ogin Page](screenshots/loggin_page.png) |

| Django  — User is Logged In | Login Page |
| :---: | :---: |
| ![User is Logged In ](screenshots/user_is_logged.png) | ![ogin Page](screenshots/loggin_page.png) |

| Django  — Sign-Up Page | - |
| :---: | :---: |
| ![SignUp Page ](screenshots/signup_page.png) | ![](screenshots/.png) |


## Tech Stack

- **Framework:** Django (Python)
- **Database:** SQLite (development)
- **Frontend:** Django Templates, HTML5, custom CSS
- **Admin & Auth:** `django.contrib.admin`, `django.contrib.auth`
- **Testing:** Django `TestCase` suite

## Architecture & Project Structure

```text
Django_Blogs/
├── .env                  # Local environment variables (not committed)
├── .gitignore
├── db.sqlite3            # Local SQLite database
├── manage.py
├── requirements.txt      # Python dependencies
└── blog_1/               # Core blog application
    ├── migrations/
    ├── static/
    │   └── blog_1/
    │       └── css/
    │           └── styles.css
    ├── templates/
    │   └── blog_1/
    │       ├── base.html
    │       └── home.html
    ├── admin.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## Engineering Highlights

- **Decoupled Static & Template Namespacing:** Static files and templates are namespaced under `blog_1/` to prevent template and asset collisions as additional Django apps are introduced.
- **No Hardcoded URLs:** Templates use the model's `get_absolute_url()` method so route changes propagate automatically across the site.
- **Test Coverage Foundation:** `tests.py` was built alongside views and models to lock in URL resolution and content rendering behavior.
- **Clean Admin Workflow:** Leverages Django's built-in admin customizations for rapid content management while keeping the public-facing views lightweight and focused.

## Getting Started

### Prerequisites

- Python 3.10+
- pip / virtualenv

### Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/Django_Blogs.git
   cd Django_Blogs
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ```

5. **Run migrations and start the development server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

6. **Access the app**
   - Frontend: `http://localhost:8000/`
   - Admin panel: `http://localhost:8000/admin/` (create a superuser with `python manage.py createsuperuser` if needed)

## Running Tests

```bash
python manage.py test
```

## Roadmap / Next Steps

- [ ] Add post tagging and category filtering
- [ ] Implement user-facing authentication for commenting
- [ ] Add pagination to the homepage post list
- [ ] Configure production deployment (PostgreSQL, static file handling via WhiteNoise/S3)

## License

This project is licensed under the MIT License — see the [license](https://github.com/bmunyiri/Django_Blog/blob/main/license) file for details.

## Contact

**Your Name**  
- GitHub: [@bmunyiri](https://github.com/bmunyiri)  


---

