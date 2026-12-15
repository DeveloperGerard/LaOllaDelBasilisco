# Fudo REST

API REST con Django y DRF.

## Ejecutar

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abrir `http://127.0.0.1:8000/admin/`.

## Front-End

```bash
npm install
cp .env.example .env
npm run dev
```

Abrir `http://localhost:5173`.

## Comprobar

```bash
python manage.py check
python manage.py test
```
