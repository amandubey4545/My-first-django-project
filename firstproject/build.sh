#!/usr/bin/env bash
set -o errexit

cd "$(dirname "$0")/.."

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate

## ... aapke purane commands (jaise pip install, migrate wagera) ke neeche ye likho:

python -c "
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'firstproject.settings')
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
try:
    if not User.objects.filter(username='finaladmin').exists():
        User.objects.create_superuser('finaladmin', 'admin@example.com', 'Aman@2026')
        print('--- SUPERUSER CREATED SUCCESSFULLY ---')
    else:
        print('--- SUPERUSER ALREADY EXISTS ---')
except Exception as e:
    print('--- ERROR CREATING SUPERUSER:', str(e), '---')
"
"