# ATELIER CONSTRUCT submission

Prepared on 20 December 2026 for the DataiX3 assignment.

ATELIER CONSTRUCT is a construction company assessment website built with Django, SQLite, HTML, CSS and JavaScript. Its Architectural Editorial design uses warm ivory, charcoal and bronze, serif headings, architectural imagery and responsive layouts. Company and concept portfolio content remains illustrative until verified information is supplied.

## Deliverables

| Deliverable | Location or status |
| --- | --- |
| Source code and setup | [Project README](../README.md) |
| GitHub repository | Pending publication |
| Live deployment | Pending deployment |
| Desktop, tablet and mobile screenshots | [Screenshot gallery](screenshots/README.md) |
| Architecture and decisions | [Project notes](project-notes.md) |
| Tests and limitations | [Test report](testing.md) |
| AI assistance disclosure | [AI tools](ai-tools.md) |
| Behaviour specification | [OpenSpec specification](../openspec/specs/website/spec.md) |

The local implementation and its documentation are available. Public repository and deployment URLs must be added before final submission. The deadline is Tuesday, 22 December 2026, before 12 PM IST.

## Website coverage

| Page type | Local route | Purpose |
| --- | --- | --- |
| Home | / | Introduction, selected concepts and enquiry links |
| About | /about/ | Company presentation and approach |
| Services | /services/ | Service presentation and process |
| Projects | /projects/ | Published projects and labelled concept studies |
| Individual project | /projects/<id>/ and /project-detail/ | Database project details and reusable concept detail page |
| Contact | /contact/ | Validated contact enquiry |
| Request a Quote | /request-a-quote/ | Validated project request |

## Functional demonstration

1. Open Contact and submit sample details. Required or invalid fields display errors.
2. Submit a valid enquiry and confirm the success message.
3. Log in to /admin/ with an authorised staff account and open Contact enquiries.
4. Repeat with Request a Quote and inspect Quote requests.
5. Create a Project in admin with verified content. If uploading an image, supply alternative text.
6. Save with Published disabled. The project remains absent from the public portfolio.
7. Enable Published, then visit Projects and open its detail page.

Use a locally created admin account when evaluating a fresh checkout. Credentials and visitor records are excluded from the submission.

## Submission status

Six automated tests passed on SQLite, including browser submissions and database assertions. Twenty-one current screenshots cover seven page types at three widths. The test report distinguishes automated coverage from outstanding manual checks.

PostgreSQL is intended for deployment and has not been configured or tested. Deployment, full keyboard and contrast review, and verified company content remain pending. Email notifications and visitor-facing AI features are not implemented.

