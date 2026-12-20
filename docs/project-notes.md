# Architecture and implementation

## Current stack

Django handles routing, HTML templates, validation, database access and administration. SQLite provides local storage in db.sqlite3 when DATABASE_URL is not set. PostgreSQL is used when DATABASE_URL points to a PostgreSQL database. HTML, shared CSS and vanilla JavaScript provide the interface.

Runtime dependencies are pinned in requirements.txt. Pillow supports project image fields and python-dotenv loads local configuration. Playwright is an optional verification dependency.

## Code organisation

| Location | Responsibility |
| --- | --- |
| config/settings.py | Environment, database, static and media settings |
| website/models.py | ContactEnquiry, QuoteRequest and Project |
| website/forms.py | ModelForms and start-date validation |
| website/views.py | Page rendering, submission saving and publication filtering |
| website/admin.py | Project editing and submission review |
| website/templates/website/ | Seven page templates |
| assets/ | Shared styles and browser scripts |
| website/migrations/ | Versioned database schema |
| website/tests.py | Django behaviour tests |
| docs/browser_check.py | Edge browser checks and screenshot capture |

## Data flow

A form POST passes Django CSRF checking and ModelForm validation. Valid data is saved and followed by a redirect with a confirmation message. Invalid submissions display errors and retain entered values. A database save error produces retry feedback. No email delivery is configured.

Contact enquiries contain name, email, optional phone, subject and message. Quote requests contain name, email, phone, project type, location, optional budget and start date, and project description. Both record creation time and review status.

Project records contain title, category, optional location, description, optional image and alternative text, and publication status. Draft detail URLs return 404. Uploaded images require alternative text through model validation.

## Design decisions

Django ModelForms keep validation aligned with model fields. Built-in administration provides editing and review without a separate management frontend. Submission fields are read only in admin except the reviewed flag. Shared submission handling avoids duplicating the save and redirect flow.

SQLite makes local setup independent of a database server. Set DATABASE_URL to a PostgreSQL connection string for Neon or another PostgreSQL host. The earlier MySQL configuration was removed. Existing MySQL records were left untouched and were not imported. Apply migrations after configuring a PostgreSQL connection and verify database-specific behavior before deployment.

Secrets are loaded from ignored .env. A fresh checkout requires its own secret key and admin account. The existing local admin credentials are not distributed in documentation.

## Render commands

For a Render web service, use the following build and start commands:

```text
Build: pip install -r requirements.txt && python manage.py collectstatic --noinput
Start: python manage.py migrate --noinput && python manage.py seed_projects && python manage.py seed_enquiries && python manage.py seed_quote_requests && python manage.py ensure_admin && gunicorn config.wsgi:application
```

WhiteNoise serves the collected static assets. Set `DATABASE_URL`, `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `ADMIN_USERNAME`, and `ADMIN_INITIAL_PASSWORD` in Render's environment settings. The start command applies migrations, adds missing illustrative projects, and creates the initial superuser when absent. It never resets an existing admin password. `ADMIN_EMAIL` is optional.

## Ponytail review

The installed Ponytail skill guided review of complexity and reuse. The implementation uses Django's existing forms, ORM, admin and test runner. No separate API framework was introduced.

This review does not constitute an independent security audit. Public launch still requires deployment configuration and verification. Previously exposed MySQL credentials should be rotated if that account remains in use.

## Content and assets

The company presentation and concept projects are assessment material. Do not present them as verified business history or completed client work. Architectural photographs are externally hosted illustrations. Complete an asset source and licence review before public submission. Uploaded project media requires the owner's permission.

## Known limitations

PostgreSQL, hosted deployment and email delivery have not been tested. Full keyboard navigation, contrast, image alternatives and all interactive controls still require manual review. Browser coverage currently uses Microsoft Edge with reduced motion enabled. No visitor-facing AI feature is implemented.


## Database portfolio

Hardcoded project records were replaced with website/seeds/projects.json. The seed_projects management command uses unique seed keys and get_or_create inside a transaction. Development runserver applies migrations and invokes the seed command before serving. Deployment should run these commands explicitly. Home, listing and detail pages render database records. Seeded concepts retain their fictional label. Deletion permits recreation on startup, while unpublishing preserves hidden status.

## Enquiry modal

Contact links open a native dialog with a contact form loaded from Django. Contact-page visitors open the form using Send an enquiry. JavaScript submissions use JSON responses, keep field errors inline, disable repeated clicks while saving, and display a dismissible confirmation toast. Escape and the close button dismiss the dialog when no submission is in progress. Without JavaScript, the original Contact page and POST flow remain available. Quote requests continue to use their separate page.

## Enquiry button states

The enquiry button shows Submit enquiry, Sending with a spinner, Review and submit for invalid fields, Try again on failure, and Sent successfully after a confirmed save. Success remains visible in the dialog until dismissed. Closing shows the confirmation toast. Reopening clears the successful form and restores the initial button. Reduced-motion preferences stop the spinner animation.
