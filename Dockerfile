FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Clé factice, utilisée uniquement pendant le build
RUN DJANGO_SECRET_KEY=build-only python manage.py collectstatic --noinput

RUN useradd --create-home app && mkdir -p /app/media /app/data && chown app:app /app/media /app/data
USER app

EXPOSE 8000

# Remplacer "monprojet" par le nom du dossier qui contient wsgi.py
CMD ["gunicorn", "monprojet.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
