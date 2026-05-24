# PassGuard — Password Strength Checker & Manager

A Django web application that analyses password strength, checks breach databases, and generates secure passwords. Built with OWASP Top 10 security controls as part of ICT 932 Assessment 3.

## Team

- **M1:** Authentication, RBAC, 2FA
- **M2:** Password Analyser (entropy, HIBP)
- **M3:** Password Generator, CI/CD, Tests
- **M4:** Frontend Templates, JavaScript, CSS

## Features

- User registration & login with bcrypt password hashing (OWASP A02)
- Two-factor authentication via TOTP (Google Authenticator)
- Role-based access control: user / admin (OWASP A01)
- Live password strength meter with entropy scoring
- HIBP breach check using k-anonymity (only first 5 chars of SHA-1 sent)
- Cryptographically secure password generator (`secrets` module)
- Analysis history per user (admin sees all)
- 5-stage DevSecOps CI/CD pipeline (Bandit SAST, pip-audit, pytest, OWASP ZAP)

## Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/YOUR-USERNAME/passguard.git
cd passguard
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run migrations

```bash
python manage.py makemigrations accounts analyser
python manage.py migrate
```

### 5. Create admin user (optional)

```bash
python manage.py createsuperuser
```

Then log in to `/admin/`, click the user, and change `role` to `admin`.

### 6. Run the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Docker (alternative)

```bash
docker-compose up --build
```

Open http://localhost:8000/

## Security Tools

| Tool | Command |
|------|---------|
| **Bandit (SAST)** | `bandit -r . --exclude ./venv,./tests` |
| **pip-audit** | `pip-audit -r requirements.txt` |
| **OWASP ZAP** | Runs automatically in CI/CD pipeline |

## Tests

```bash
pytest tests/ -v
```

10 tests covering authentication, analyser logic, and access control.

## OWASP Controls Implemented

| OWASP | Control |
|-------|---------|
| A01 — Broken Access Control | RBAC decorators, admin-only views |
| A02 — Cryptographic Failures | bcrypt password hashing, HTTPS-ready |
| A03 — Injection | Django ORM only, no raw SQL |
| A07 — Auth Failures | 2FA mandatory, session-based pre-auth |
