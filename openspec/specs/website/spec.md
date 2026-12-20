# Website specification

## Purpose

Provide the seven-page construction company website with usable enquiry forms and an administrator-managed portfolio.

## Requirements

### Requirement: Public pages
The system SHALL provide Home, About, Services, Projects, individual project details, Contact and Request a Quote with responsive navigation.

#### Scenario: Visitor opens a page
- WHEN a visitor opens any public page
- THEN the page renders with one primary heading and usable navigation.

### Requirement: Contact enquiries
The system SHALL validate and store name, email, optional phone, subject and message in the configured database (SQLite during local development).

#### Scenario: Valid contact submission
- WHEN required values and field formats are valid
- THEN one enquiry is saved and the visitor receives confirmation after a redirect.

#### Scenario: Invalid submission
- WHEN any field is invalid
- THEN errors and entered values are shown and no enquiry is stored.

### Requirement: Quote requests
The system SHALL validate name, email, phone, project type, location, optional budget, optional start date and project description.

#### Scenario: Quote validation
- WHEN a date is in the past or a choice is unsupported
- THEN the submission is rejected with field feedback.

### Requirement: Administration
The system SHALL restrict administration to authorised staff and provide project editing and submission review.

#### Scenario: Publish a project
- WHEN an administrator enables publication
- THEN the project is listed publicly and its detail page becomes accessible.

#### Scenario: Draft project
- WHEN a project is unpublished
- THEN it is absent from the public list and its detail URL returns 404.

### Requirement: Environment configuration
The system SHALL load credentials from environment configuration and exclude local secrets from version control.

#### Scenario: Missing secret key
- WHEN no secret key is configured
- THEN application startup fails instead of using a shared fallback key.

### Requirement: Honest content
The system SHALL label fictional portfolio studies and avoid fabricated company credentials.

#### Scenario: Concept portfolio
- WHEN a visitor browses illustrative projects
- THEN concept labels remain visible.

### Requirement: Submission verification
The project SHALL document tests, AI assistance and outstanding deliverables.

#### Scenario: Submission readiness
- WHEN final submission is prepared
- THEN repository and deployment URLs, desktop and mobile screenshots and setup documentation are available.
