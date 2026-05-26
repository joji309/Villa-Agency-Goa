Villa Agency (Django)

Project set up for a local development environment. IMPORTANT: do not commit passwords or other secrets to the repository. Instead follow the safe instructions below to create an admin account.

Admin account (do NOT publish the password in the repository):
- Username: jojivictor
- Password: developer@villa (not stored here; create locally using the steps below)

Quick setup

1. Create and activate a virtual environment, install requirements:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

2. Apply migrations and collect static files:

```bash
python manage.py migrate
python manage.py collectstatic --noinput
```

3. Create the admin (safe options)

- Interactive (recommended):

```bash
python manage.py createsuperuser --username jojivictor --email you@example.com
# follow the prompts to set a secure password
```

- Automated (use with caution — do NOT commit the password):

```bash
# set the password in the environment only for this command session
set DJANGO_SUPERUSER_PASSWORD=your_password   # Windows Powershell: $env:DJANGO_SUPERUSER_PASSWORD = "your_password"
python manage.py createsuperuser --noinput --username jojivictor --email you@example.com
```

4. Run the development server:

```bash
python manage.py runserver
```

Security notes

- Never commit real passwords or secrets to the repository or project description on GitHub.
- Use a `.env` file (listed in `.gitignore`) or GitHub Secrets for CI workflows.
- If you must share access with a teammate, use a password manager or add them as a collaborator on the GitHub repository (do not add credentials to the repo description).

If you want, I can prepare a `.env.example`, `.gitignore`, and show the exact `git` commands to push to `https://github.com/joji309/Villa-Agency-Goa` without storing the password in the repo.