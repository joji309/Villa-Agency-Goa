﻿# Villa Agency (Django)

A full-stack real estate website built with Django, featuring property listings, contact forms, visit scheduling, and a customized admin panel (Jazzmin).

## Quick Setup (Local Development)

```bash
# Clone the repo
git clone https://github.com/joji309/Villa-Agency-Goa.git
cd Villa-Agency-Goa

# Create and activate virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy env file and edit values
cp .env.example .env

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Run dev server
python manage.py runserver
```

## Production Deployment

This project is configured for production with:
- **WhiteNoise** for serving static files
- **Gunicorn** as the WSGI server
- **dj-database-url** for database configuration via `DATABASE_URL`
- **python-dotenv** for `.env` file support
- Environment-based `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS`

### Environment Variables

| Variable | Description | Example |
|---|---|---|
| `SECRET_KEY` | Django secret key | A long random string |
| `DJANGO_DEBUG` | Enable debug mode | `False` |
| `DATABASE_URL` | Database connection string | `sqlite:///db.sqlite3` |
| `ALLOWED_HOSTS` | Comma-separated hostnames | `myapp.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated origins | `https://myapp.onrender.com` |

## Security Notes

- Never commit `.env` or `db.sqlite3` to version control.
- Always use a strong, unique `SECRET_KEY` in production.
- Set `DJANGO_DEBUG=False` in production.
