# InfoApps

Monorepo: backend (Flask), mobile (Flutter), admin (Next.js), infra (docker-compose, OCI).

- Backend: `backend/`
- Mobile: `mobile_app/`
- Admin: `admin_panel/`
- Infra: `infra/`
- Docs: `docs/`

Quickstart (local):
1) Backend
```
cd backend
python -m venv .venv && .venv/Scripts/activate
pip install -r requirements.txt
set DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/infomobile
set SECRET_KEY=dev
set JWT_SECRET_KEY=dev
alembic upgrade head
python run.py
```
2) Docker
```
cd infra
docker compose up --build
```

Endpoints:
- GET `/api/v1/health`
- POST `/api/v1/auth/register`, `/login`, `/refresh`
- POST `/api/v1/devices`, DELETE `/api/v1/devices/:id`

OCI (SSH) workflow resumido:
- Copiar unidad systemd: `sudo cp infra/oci/infoapps-backend.service /etc/systemd/system/ && sudo systemctl daemon-reload`
- Deploy: `cd infra/oci && chmod +x deploy.sh && ./deploy.sh ubuntu@<ip-oci> /opt/infoapps`
- Editar variables reales en la unidad y `sudo systemctl restart infoapps-backend`

Más detalles en `docs/README.md`.
