# ATELIER CONSTRUCT

ATELIER CONSTRUCT is a Django construction company website with an Architectural Editorial interface. The public site contains the Home, About, Services, Projects, Project Details, Contact, and Request a Quote pages. Project and form data are stored through Django models.

Concept projects and sample enquiries are fictional assessment data. Do not present them as verified company work.

## Visual preview

Selected above-the-fold captures from the completed website:

| Desktop home | Mobile home |
| --- | --- |
| ![ATELIER CONSTRUCT desktop home](docs/screenshots/readme-desktop.png) | ![ATELIER CONSTRUCT mobile home](docs/screenshots/readme-mobile.png) |

### Admin dashboard

![ATELIER CONSTRUCT admin dashboard](docs/screenshots/readme-admin.png)

### Admin projects list

![ATELIER CONSTRUCT admin projects list](docs/screenshots/readme-admin-projects.png)

See the [complete screenshot gallery](docs/screenshots/README.md) for desktop, tablet, and mobile captures of every page type.

## Technology

- Python and Django
- SQLite for local development
- PostgreSQL for hosted deployment, including Neon
- Django templates, HTML, CSS, and vanilla JavaScript
- Gunicorn for the production WSGI server
- WhiteNoise for collected static files
- Pillow for uploaded project images

## Clone the repository

```powershell
git clone https://github.com/DiljithCT/ATELIER-Constructions.git
cd ATELIER-Constructions
```

## Local setup with SQLite

Use Python 3.12 or newer. Create a virtual environment and install the pinned dependencies:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and set a local secret key. Leave `DATABASE_URL` blank to use the local `db.sqlite3` database. Set `DEBUG=True` and include `localhost,127.0.0.1` in `ALLOWED_HOSTS`.

Run the migrations and start the development server:

```powershell
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py runserver
```

The custom development server applies migrations and seeds missing concept projects, contact enquiries, and quote requests automatically. Open the site at `http://127.0.0.1:8000/`.

## Local admin access

Create a local administrator interactively:

```powershell
.venv\Scripts\python.exe manage.py createsuperuser
```

Then open `http://127.0.0.1:8000/admin/`. The admin area manages projects, contact enquiries, and quote requests.

Contact enquiries are listed at `/admin/website/contactenquiry/`. An individual record uses `/admin/website/contactenquiry/<id>/change/` after authentication.

For a non-interactive deployment account, set `ADMIN_USERNAME`, `ADMIN_EMAIL`, and `ADMIN_INITIAL_PASSWORD` in the environment and run:

```powershell
.venv\Scripts\python.exe manage.py ensure_admin
```

`ensure_admin` creates the configured superuser once. It does not reset an existing password. Never commit `.env`, passwords, database URLs, or private uploaded media.

## Forms and validation

Contact and quote forms use Django ModelForms, CSRF protection, server-side field validation, and database error handling. Browser JavaScript provides immediate required-field, email, phone, length, and date feedback. Backend validation remains authoritative for direct or forged requests.

The contact form is available at `/contact/`. The project quote form is available at `/request-a-quote/`. The backend health endpoint is `/health/`; it returns a simple status response without querying the database.

## Seed data

The seed files are:

- `website/seeds/projects.json`
- `website/seeds/enquiries.json`
- `website/seeds/quote_requests.json`

To seed manually:

```powershell
.venv\Scripts\python.exe manage.py seed_projects
.venv\Scripts\python.exe manage.py seed_enquiries
.venv\Scripts\python.exe manage.py seed_quote_requests
```

Seeding does not overwrite existing admin edits. Seeded submissions are clearly marked as demonstration data.

## Deployment with Neon and Render

Use Neon for the hosted PostgreSQL database and Render for the Django backend Web Service. Create the Neon project first, then connect the GitHub repository to Render and deploy the `main` branch.

### 1. Create the Neon database

1. Create a project in the [Neon Console](https://console.neon.tech/).
2. Copy the pooled PostgreSQL connection string from the **Connect** dialog.
3. Keep the connection string private. It should contain `sslmode=require` and must not be committed to the repository.

### 2. Create the Render backend service

Create a Render **Web Service** connected to this repository. Use the `main` branch and Python runtime.

Build command:

```text
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

Start command:

```text
python manage.py migrate --noinput && python manage.py seed_projects && python manage.py seed_enquiries && python manage.py seed_quote_requests && python manage.py ensure_admin && gunicorn config.wsgi:application
```

Set these Render environment variables:

```text
DEBUG=False
SECRET_KEY=<fresh Django secret key>
ALLOWED_HOSTS=atelier-constructions.onrender.com
DATABASE_URL=<Neon PostgreSQL connection string with sslmode=require>
ADMIN_USERNAME=<admin username>
ADMIN_EMAIL=<admin email, optional>
ADMIN_INITIAL_PASSWORD=<strong initial password>
```

The start command applies migrations, adds demonstration records when they are missing, creates the initial administrator when needed, and starts the Django backend with Gunicorn. Set `DATABASE_URL` in Render's environment settings, not in GitHub. Set `ALLOWED_HOSTS` to the Render hostname and add any custom domain when it is configured. After deployment, check `https://atelier-constructions.onrender.com/health/` and open `/admin/` to confirm the administrator and seeded records are available.

## Verification commands

Run Django’s checks and the website tests:

```powershell
.venv\Scripts\python.exe manage.py check
.venv\Scripts\python.exe manage.py test website --noinput
```

The optional browser verification script uses Playwright and Microsoft Edge:

```powershell
.venv\Scripts\python.exe manage.py test docs.browser_check --noinput
```

Review `docs/testing.md` for the recorded test scope and limitations. Do not describe an untested deployment or feature as working.

## Project structure

```text
config/                  Django settings, URLs, and WSGI configuration
website/                 Models, views, forms, admin, templates, seeds, and migrations
assets/css/              Shared design tokens, layout, components, and page styles
assets/js/               Navigation, theme, form, project, and enquiry interactions
docs/                    Testing, submission, screenshots, AI notes, and architecture notes
requirements.txt         Pinned runtime dependencies
AGENTS.md                Project instructions for future work
```

## Skills and tools used

- OpenSpec was used for lightweight specification and change organisation. Its project files are in `.agents/skills/` and `openspec/`.
- Ponytail was used to review implementation simplicity, reuse, and unnecessary complexity.
- Playwright is used by the optional browser verification script for responsive screenshots and interaction checks.
- No visitor-facing AI feature is currently implemented.

## Documentation

- [Architecture and implementation notes](docs/project-notes.md)
- [AI tools and feature notes](docs/ai-tools.md)
- [Testing report](docs/testing.md)
- [Submission notes](docs/submission.md)
- [Screenshot gallery](docs/screenshots/README.md)
