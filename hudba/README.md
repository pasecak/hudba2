# Hudba – katalog hudebníků a písní

Django aplikace pro evidenci hudebníků a jejich písní (vazba 1:N).

## Požadavky
- Python 3.10+
- Django (viz `requirements.txt`)

## Spuštění ve Windows
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

## Spuštění v Linuxu / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Aplikace poběží na http://127.0.0.1:8000/. Administrace je na
http://127.0.0.1:8000/admin/.

Databáze SQLite se vytvoří automaticky při migraci. Soubor `db.sqlite3`
není určený do Git repozitáře. Migrace v `katalog/migrations/` naopak
v repozitáři zůstávají.
