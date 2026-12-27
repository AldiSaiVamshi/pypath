# PyPath full-stack application

PyPath is a Django learning platform with PostgreSQL support. Learners can create an account, browse the 10-phase roadmap and lessons, save lesson progress, bookmark lessons, and keep private notes. Django templates are served from the same application.

## Run locally

Requires Python 3.12 or newer.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate --run-syncdb
python manage.py seed_course
python manage.py runserver
```

Open `http://127.0.0.1:8000`. Create an account through **Create account**. For Django admin, create a staff account with `python manage.py createsuperuser` and visit `/admin/`.

Local development uses SQLite. Set `DATABASE_URL` to a PostgreSQL connection string to use PostgreSQL.

## Publish with GitHub and Render

GitHub stores the source code. GitHub Pages cannot run Django, authentication, or PostgreSQL. This project includes `render.yaml` so Render can host the live Python app and database.

1. Create a public GitHub repository and upload the contents of this project folder to its root.
2. In Render, choose **New → Blueprint** and connect the GitHub repository.
3. Review the resources in `render.yaml`, then apply the Blueprint.
4. Open the generated `onrender.com` address. The build installs dependencies, collects static files, creates database tables, and seeds the curriculum.

The Blueprint selects Render free plans. Check the current plan limits and database retention before relying on it for learner data. Upgrade the database plan for durable production use. Keep `SECRET_KEY` private; Render generates it from the Blueprint.

## Security included

- Django password hashing and account/session authentication.
- CSRF protection on state-changing forms.
- Ownership checks for notes and user-specific progress/bookmarks.
- ORM queries and server-side form validation.
- Secure cookies, HTTPS redirect, HSTS, content-type, and frame settings when `DEBUG=False`.
- Secrets and database URLs supplied through environment variables.

Before a production release, create a staff account, verify the deployed host and HTTPS behavior, and run Django deployment checks against production.

## Starter curriculum

The seed command loads all 10 roadmap phases, 10 Python lessons from beginner to advanced foundations, and 5 Django lessons. Add phase lessons in `/admin/`; each lesson supports written content, a code example, and a quiz answer.

