# InfoApps Monorepo

Servicios:
- backend/ (Flask API)
- mobile_app/ (Flutter)
- admin_panel/ (Next.js)
- infra/ (docker-compose)

## Desarrollo rápido

1. Backend local
```
cd backend
python -m venv .venv && .venv/Scripts/activate
pip install -r requirements.txt
set DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/infomobile
set SECRET_KEY=dev
set JWT_SECRET_KEY=dev
python run.py
```

2. Docker (DB + backend)
```
cd infra
docker compose up --build
```

3. Endpoints iniciales
- GET /api/v1/health
- POST /api/v1/auth/register
- POST /api/v1/auth/login
- POST /api/v1/auth/refresh
- POST /api/v1/devices
- DELETE /api/v1/devices/:id

## Migraciones (Alembic)
```
cd backend
alembic revision --autogenerate -m "init"
alembic upgrade head
```

## FCM
- Variable `FCM_SERVER_KEY` en entorno del backend.

## Despliegue en OCI por SSH
Prerequisitos en VM: Python 3.11, Postgres o conexión a DB gestionada, systemd.

1) Copiar unidad systemd (como root):
```
sudo cp infra/oci/infoapps-backend.service /etc/systemd/system/
sudo systemctl daemon-reload
```

2) Deploy por SSH (desde local):
```
cd infra/oci
chmod +x deploy.sh
./deploy.sh ubuntu@<ip-oci> /opt/infoapps
```

3) Variables de entorno: editar `/etc/systemd/system/infoapps-backend.service` con valores reales y `sudo systemctl restart infoapps-backend`.

## Configuración
Copiar `backend/config.env.example` a entorno real y exportar variables equivalentes.

## Próximos pasos
- Migraciones Alembic y modelos completos
- Registro de dispositivos FCM
- Panel: CRUD usuarios y campañas
