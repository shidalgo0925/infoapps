#!/usr/bin/env bash
set -euo pipefail

# Usage: ./deploy.sh user@host /opt/infoapps
REMOTE=${1:?"user@host required"}
REMOTE_DIR=${2:-/opt/infoapps}

# Build backend image locally if needed (optional)
# docker build -t infoapps-backend:latest ../backend

# Sync files (backend only for now)
rsync -az --delete ../backend ${REMOTE}:${REMOTE_DIR}/

# Create venv and install deps
ssh -o StrictHostKeyChecking=no ${REMOTE} <<'EOF'
set -e
APP_DIR=${REMOTE_DIR}/backend
python3 -m venv ${APP_DIR}/.venv
source ${APP_DIR}/.venv/bin/activate
pip install --upgrade pip
pip install -r ${APP_DIR}/requirements.txt
# migrations (optional): alembic upgrade head
EOF

# Restart service
ssh -o StrictHostKeyChecking=no ${REMOTE} "sudo systemctl restart infoapps-backend || true && sudo systemctl enable infoapps-backend || true"

echo "Deploy done."
